<?php 
    #FLAG-1f9e2efa74bee2010b18d4ef01c908eb (1/3)
    if(!defined('ALLOW_ACCESS')) define('ALLOW_ACCESS', true);
    session_start();

    if(isset($_GET["logout"])){
        session_destroy();
        header("Location: /");
        die();
    }

    if(!isset($_SESSION["id"])){
        $_SESSION["id"] = 0;
    }
    
    require_once 'config.php';

    if($_SERVER["REQUEST_URI"] === "/"){
        header("Location: /login");
        die();
    }

    $page = explode('?', substr($_SERVER["REQUEST_URI"], 1), 2)[0];
    if($page === "index"){
        header("Location: /login");
        die();
    }
?>
<!DOCTYPE html>
<html>
    <head>
        <title>Prince Bubba's Security Portal</title>
        <script type="text/javascript" src="https://code.jquery.com/jquery-3.5.1.js"></script>
        <script type="text/javascript" src="js/bootstrap.bundle.min.js"></script>
        <link rel="stylesheet" type="text/css" href="css/bootstrap.min.css">
        <style type="text/css">
            body {
                background: #333;
            }
        </style>
    </head>
    <body>
        <div class="container"><?php include($page.".php"); ?></div>
    </body>
</html>