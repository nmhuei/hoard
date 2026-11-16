
async function submitFlag() {
  var flag = document.getElementById('flag-input').value.trim();
  var res  = document.getElementById('result');
  if (!flag) {
    res.textContent = '>> no signal received';
    res.className = 'result err';
    return;
  }
  res.textContent = '>> transmitting...';
  res.className = 'result';
  try {
    var r = await fetch('/challenges/excavation/submit', {
      method: 'POST',
      headers: {'Content-Type':'application/json'},
      body: JSON.stringify({flag: flag}),
    });
    var d = await r.json();
    res.textContent = (d.correct ? '>> ACK :: ' : '>> NAK :: ') + d.message;
    res.className = 'result ' + (d.correct ? 'ok' : 'err');
  } catch (e) {
    res.textContent = '>> transmission failed';
    res.className = 'result err';
  }
}
document.getElementById('flag-input')
  .addEventListener('keydown', function(e) {
    if (e.key === 'Enter') submitFlag();
  });
