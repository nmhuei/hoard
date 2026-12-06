    <html>
	<head>
	    <title>
		Some Website
	    </title>
	    <style>
	     .center {

		 position: fixed;
		 top: 50%;
		 left: 50%;
		 margin-top: -150px;
		 margin-left: -275px;
	     }
	    </style>
	</head>
	<body>
	    <div class="center" style="text-align:center">
		<img style="margin-bottom:25px" src="logo.png" />

		<div style="font-size:25px; margin-bottom: 25px">
		    Hello, doctor. Welcome to the Observation Unit Center. 
		</div>

		<div style="font-size:25px; margin-bottom: 25px">
		    Please identify yourself.
		</div>

		
		<form style="font-size:17px; margin-bottom: 25px" method="POST" action="index.php">
		    Employee I.D. number:
		    <input type="text" name="username" style="margin-bottom:10px">
		    <br />
		    <input style="font-size:17px;" type="submit" value="Login">
		</form>
	    </div>
	</body>
    </html>

