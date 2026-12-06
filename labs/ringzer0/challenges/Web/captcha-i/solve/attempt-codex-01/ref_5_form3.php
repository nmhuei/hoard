<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN"
        "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd">
<html xmlns="http://www.w3.org/1999/xhtml">
<head>
<head>
    <title>R&D Internal Captcha Testing Captcha III (RICTCI)</title>
        <link href="bootstrap.css" rel="stylesheet">
<style type="text/css">
captcha { font-family: sans-serif; font-size: 0.8em; padding: 20px; }
#result { border: 1px solid green; width: 300px; margin: 0 0 35px 0; padding: 10px 20px; font-weight: bold; }
#change-image { font-size: 0.8em; }
</style>
</head>
<body onload="document.getElementById('captcha-form').focus()">
    <div class="navbar navbar-inverse navbar-fixed-top">
      <div class="navbar-inner">
        <div class="container">
          <button type="button" class="btn btn-navbar" data-toggle="collapse" data-target=".nav-collapse">
            <span class="icon-bar"></span>
            <span class="icon-bar"></span>
            <span class="icon-bar"></span>
          </button>
          <a class="brand" href="#">R&D Internal Captcha Testing (RICT)</a>
          <div class="nav-collapse collapse">
            <ul class="nav">
              <li><a href="./form1.php">Captcha I</a></li>
              <li><a href="./form2.php">Captcha II</a></li>
              <li class="active"><a href="./form3.php">Captcha III</a></li>
              <li><a href="./form4.php">Captcha IV</a></li>
            </ul>
        </div>
        </div>
      </div>
    </div>

    <div class="container">
<br><br><br><br><br><br>
<p><strong>Write the following word:</strong></p>

<form method="POST" id="Form1" action="captcha3.php">
<img src="captcha/captchabroken3.php?new" id="captcha" /><br/>
<a href="#" onclick="
    document.getElementById('captcha').src='captcha/captchabroken3.php?'+Math.random();
    document.getElementById('captcha-form').focus();"
    id="change-image">Not readable? Change text.</a><br/><br/>


<input type="text" name="captcha" id="captcha-form" /><br/>
<input type="submit" />
</form>
</div>
</div>
</body>
</html>
