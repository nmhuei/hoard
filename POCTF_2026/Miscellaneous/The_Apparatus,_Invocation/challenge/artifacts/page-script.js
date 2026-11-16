
  (function () {
    "use strict";

    const N = 7;
    const initialBits = [1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 1, 1, 1, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0, 1, 1, 1];
    const alreadySolved = false;
    const presetFlag    = "";

    const $board   = document.getElementById('board');
    const $count   = document.getElementById('press-count');
    const $status  = document.getElementById('status');
    const $reset   = document.getElementById('reset-btn');
    const $flagBox = document.getElementById('flag-box');
    const $flagTxt = document.getElementById('flag-text');

    let state   = initialBits.slice();  // 49-element 0/1 array, row-major
    let presses = [];                   // [{r, c}, ...]
    let locked  = false;                // freezes input after a successful submit

    // Build the grid
    const cells = [];
    for (let r = 0; r < N; r++) {
      for (let c = 0; c < N; c++) {
        const cell = document.createElement('button');
        cell.type = 'button';
        cell.className = 'cell';
        cell.dataset.r = r;
        cell.dataset.c = c;
        cell.setAttribute('role', 'gridcell');
        cell.setAttribute('aria-label',
          `Candle at row ${r+1} column ${c+1}`);
        cell.addEventListener('click', () => onClick(r, c));
        $board.appendChild(cell);
        cells.push(cell);
      }
    }

    function idx(r, c) { return r * N + c; }
    function render() {
      let lit = 0;
      for (let i = 0; i < N * N; i++) {
        const on = state[i] === 1;
        cells[i].classList.toggle('lit', on);
        cells[i].setAttribute('aria-pressed', on ? 'true' : 'false');
        if (on) lit++;
      }
      return lit;
    }
    function setSolvedAppearance() {
      cells.forEach(c => c.classList.add('solved'));
    }

    function toggle(r, c) {
      const offsets = [[0,0],[-1,0],[1,0],[0,-1],[0,1]];
      for (const [dr, dc] of offsets) {
        const nr = r + dr, nc = c + dc;
        if (nr >= 0 && nr < N && nc >= 0 && nc < N) {
          state[idx(nr, nc)] ^= 1;
        }
      }
    }

    function onClick(r, c) {
      if (locked) return;
      toggle(r, c);
      presses.push({ r, c });
      $count.textContent = presses.length;
      const lit = render();
      if (lit === 0) {
        $status.textContent = 'The apparatus is quieting...';
        $status.className = 'status stir';
        submit();
      } else {
        $status.textContent = 'The apparatus is stirring.';
        $status.className = 'status stir';
      }
    }

    async function submit() {
      locked = true;
      try {
        const r = await fetch(window.location.pathname + 'complete', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ clicks: presses }),
        });
        const d = await r.json();
        if (d.ok) {
          $status.textContent = d.message || 'Silent. The apparatus speaks.';
          $status.className   = 'status quiet';
          $flagTxt.textContent = d.flag;
          $flagBox.classList.add('show');
          setSolvedAppearance();
        } else {
          $status.textContent = d.message || 'The apparatus rejects the sequence.';
          $status.className   = 'status err';
          locked = false;  // let them try again
        }
      } catch (e) {
        $status.textContent = 'Network error. Try again.';
        $status.className   = 'status err';
        locked = false;
      }
    }

    $reset.addEventListener('click', () => {
      if (locked) return;
      state = initialBits.slice();
      presses = [];
      $count.textContent = 0;
      $status.textContent = 'The apparatus is stirring.';
      $status.className = 'status stir';
      render();
    });

    // Initial paint
    render();

    // If the team already solved on a previous visit, show the flag and
    // freeze input. They can still play around if they reset, but their
    // solve is already recorded.
    if (alreadySolved && presetFlag) {
      $flagTxt.textContent = presetFlag;
      $flagBox.classList.add('show');
      $status.textContent = 'This invocation has already been completed.';
      $status.className   = 'status quiet';
      setSolvedAppearance();
      locked = true;
    }
  })();
  