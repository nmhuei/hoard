
<html>
    <head>
	<meta http-equiv="Content-Type" content="text/html; charset=UTF-8">
	<title>X-Ray Brain Analysis</title>
	<link href="https://fonts.googleapis.com/css?family=Josefin+Sans" rel="stylesheet">
	<style>
	 body {
	     background-color: #e1e1e1;
	     font-family: 'Josefin Sans', sans-serif;

	 }

	 h1 {
	     padding-top: 20px;
	 }

	 .description {
	     padding-top: 20px;
	     font-size: 1.5em;
	 }

	 input {
	     background-color: #525e6a;
	     border: none;
	     border-radius: 8px;
	     color: white;
	     padding: 20px;
	     text-align: center;
	     text-decoration: none;
	     display: inline-block;
	     font-size: 16px;
	     margin: 4px 2px;
	     cursor: pointer;
	 }


	</style>
    </head>

    <body>
	<center>
	    <iframe src="/getimage.php?id=1&quality=75" width="1617px" height="500px;">
	    </iframe>

	    <h1>Beyond Reality: You and beyond</h1>

	    <br />
	    <input id="back" name="back" type="button" value="back" />
	    <input id="next" name="next" type="button" value="next" />
	    <div class="description" id="description1" style="display: block;">
		<p>Beyond Reality allows you to unlock your true potential. Be yourself. Expand your horizons. Enjoy life to its fullest, and keep discovering.</p>
	    </div>
	    <div class="description" id="description2" style="display: none;">
		<p>Tranquility of mind is at your doorstep. You are an active person. As you recharge, Beyond Reality recharges. Quiet nights await.</p>	
	    </div>
	    <div class="description" id="description3" style="display: none;">
	    	<p>Your brain is a complex labyrinth. You have a lifetime to learn how to live through it. Nature's perfection, improved.</p>
	    </div>
	    <div class="description" id="description4" style="display: none;">
	    	<p>Your feelings, memories and emotions are yours. Let your best moments in your life impregnate you, forever. <!--  May these images full of magick stay forever. //Legal asked us to remove this until further notice.-->
	    </div>
	    <div class="description" id="description5" style="display: none;">
	    	<p>Go to your local NeuroSoft clinic to learn what Beyond Reality can do for you. Our specialists are there to help you become who you want to be.</p>
	    </div>
	    

	</center>
    </body>
    <script>
     var id = 1;
     var max = 5;

     function rotate(direction) {
	 var iFrame = document.getElementsByTagName("iframe")[0];
	 
	 if (direction == "next") {
	     if ((id + 1) > max) {
		 return; 
	     } else {
		 id += 1; 
	     }
	 }  else {
	     if ((id - 1) < 1) {
		 return;
	     } else {
		 id -= 1;
	     }
	 }
	 iFrame.src = `/getimage.php?id=${id}&quality=75`;

	 for (var i = 1; i <= max; i++)
	     document.getElementById(`description${i}`).style.display="none";

	 document.getElementById(`description${id}`).style.display="block";
     }

     document.getElementById("back").onclick = function() { rotate("back") }
     document.getElementById("next").onclick = function() { rotate("next") }
    </script>
</html>
