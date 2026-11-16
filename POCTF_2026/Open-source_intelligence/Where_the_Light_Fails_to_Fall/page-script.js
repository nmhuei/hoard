
  async function submitCity() {
    var city = document.getElementById('city-input').value.trim();
    var res  = document.getElementById('city-result');
    var reveal = document.getElementById('flag-reveal');
    var flagText = document.getElementById('flag-text');
    var flagInput = document.getElementById('flag-input');
    if (!city) { res.textContent = 'Enter a city.'; res.className = 'result err'; return; }
    res.textContent = '...'; res.className = 'result';
    try {
      var r = await fetch('/challenges/where-light-falls/answer', {
        method: 'POST', headers: {'Content-Type':'application/json'},
        body: JSON.stringify({city: city})
      });
      var d = await r.json();
      res.textContent = d.message;
      res.className = d.correct ? 'result ok' : 'result err';
      if (d.correct && d.flag) {
        flagText.textContent = d.flag;
        reveal.classList.add('show');
        flagInput.value = d.flag;
      }
    } catch(e) { res.textContent = 'Request failed.'; res.className = 'result err'; }
  }

  async function submitFlag() {
    var flag = document.getElementById('flag-input').value.trim();
    var res  = document.getElementById('flag-result');
    if (!flag) { res.textContent = 'Enter a flag.'; res.className = 'result err'; return; }
    res.textContent = '...'; res.className = 'result';
    try {
      var r = await fetch('/challenges/where-light-falls/submit', {
        method: 'POST', headers: {'Content-Type':'application/json'},
        body: JSON.stringify({flag: flag})
      });
      var d = await r.json();
      res.textContent = d.message;
      res.className = d.correct ? 'result ok' : 'result err';
    } catch(e) { res.textContent = 'Request failed.'; res.className = 'result err'; }
  }

  document.getElementById('city-input')
    .addEventListener('keydown', function(e) { if (e.key === 'Enter') submitCity(); });
  document.getElementById('flag-input')
    .addEventListener('keydown', function(e) { if (e.key === 'Enter') submitFlag(); });
  