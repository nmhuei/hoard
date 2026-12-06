<html>
  <body>
     <form action=# method="post" enctype="multipart/form-data">
        <label for="file">Select file to upload:</label><br/>
        <input type="file" name="file" id="file"><br/>
        <p>Are you a human?<br/>
        <input type="text" name="captcha" placeholder="11 + 23"/>
        <input type="submit" name="submit" value="Submit"/>
     </form>
  </body>
</html><hr><p><b>Source code for public reuse:</b><br><i><pre>&lt;?php

include 'utils.php';

if ($_SERVER['REQUEST_METHOD'] === 'POST'){
  if(!verifyCaptcha($_POST[&quot;captcha&quot;])){
    showMain();
    die(&quot;Invalid captcha!&quot;);
  }
  $uploaddir = &quot;./uploads/{$sessId}/&quot;;
  if (!file_exists($uploaddir)){
    mkdir($uploaddir);
  }

  $uploadfile = $uploaddir . basename($_FILES[&quot;file&quot;][&quot;name&quot;]);
  $imageFileType = pathinfo($uploadfile,PATHINFO_EXTENSION);

  if($imageFileType != &quot;jpg&quot; &amp;&amp; $imageFileType != &quot;png&quot; &amp;&amp; $imageFileType != &quot;jpeg&quot; &amp;&amp; $imageFileType != &quot;gif&quot; ) {
    die(&quot;Sorry, only JPG, JPEG, PNG &amp; GIF files are allowed.&quot;);
  }
  if(filesize($_FILES[&quot;file&quot;][&quot;tmp_name&quot;]) &gt; 100){
    die(&quot;Sorry your file is too large...&quot;);
  }
  echo &quot;&lt;pre&gt;&quot;;
  if (move_uploaded_file($_FILES[&quot;file&quot;][&quot;tmp_name&quot;], $uploadfile)) {
    echo &quot;Image uploaded successfuly &lt;a href=\&quot;{$uploaddir}\&quot;&gt;HERE!&lt;/a&gt;\n&quot;;
    // Don't want to delete the script. So i've made this hack to deny uploads.
    // i've learned the lesson. now i'm using another method.
    doMagic2($uploadfile);
  } else {
    echo &quot;Error!\n&quot;;
  }
  echo &quot;&lt;/pre&gt;&quot;;
}

showMain();
?&gt;
</pre></i>