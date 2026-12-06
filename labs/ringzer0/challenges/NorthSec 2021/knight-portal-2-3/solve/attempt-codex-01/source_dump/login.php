<?php 
    if (!defined('ALLOW_ACCESS')) {
        echo "Can't access directly."; 
        die();
    }

    use \Firebase\JWT\JWT;
    
    if(isset(getallheaders()['Authorization'])){
        $decoded = JWT::decode(substr(getallheaders()['Authorization'], strpos(getallheaders()['Authorization'], "Bearer ") + strlen("Bearer ")), PUBLIC_KEY, array('RS256'));
        if($decoded){
            $_SESSION["id"] = intval($decoded->userId);
        }
    } else {
        $payload = array(
            "iss" => "http://".HOSTNAME,
            "iat" => time(),
            "nbf" => time(),
            "exp" => time()+EXPIRATION_IN_MINUTE,
            "userId" => DEFAULT_USER_ID
        );

        $jwt = JWT::encode($payload, PRIVATE_KEY, 'RS256');
        header("Authorization: Bearer " . $jwt);
    }

    if($_SESSION["id"] !== 0){
        header("Location: /home");
        die();
    }

    if(isset($_POST["signin"], $_POST["username"], $_POST["passwd"])){
        $username = $_POST["username"];
        $passwd = $_POST["passwd"];

        $sql = new SQLite3(DB_NAME, SQLITE3_OPEN_READONLY);
        $stmt = $sql->prepare('SELECT id FROM login WHERE username=:username AND passwd=:passwd');
        $stmt->bindValue(':username', $username, SQLITE3_TEXT);
        $stmt->bindValue(':passwd', $passwd, SQLITE3_TEXT);
        $cursor = $stmt->execute();
        $result = $cursor->fetchArray(SQLITE3_ASSOC);
        if($result){ 
            $_SESSION["id"] = intval($result["id"]);
            header("Location: /home");
            die();
        }  else {
            $error = "Invalid credentials.";
        }
    }
?>
<style type="text/css">
    .login {
        border: 1px solid #aaa;
        background: #fff;
        box-shadow: 0px 0px 20px 10px rgba(0, 0, 0, 0.12);
        padding:30px;
        width: 475px;
        margin: auto;
        position: absolute;
        top: 50%;
        left: 50%;
        -ms-transform: translate(-50%, -50%);
        transform: translate(-50%, -50%);
    }
</style>
<div class="login">
    <form method="POST" action="/login">
        <h1>Prince Bubba's Security Portal</h1>
        <hr>
        <?php if(isset($error) && !empty($error)){ ?><div class="alert alert-danger"><?php echo $error; ?></div><?php } ?>
        <div class="form-group">
            <label for="username">Username</label>
            <input type="text" class="form-control" name="username" id="username">
        </div>
        <div class="form-group">
            <label for="passwd">Password</label>
            <input type="password" class="form-control" name="passwd" id="passwd">
        </div>
        <button type="submit" class="btn btn-primary" name="signin" value="signin">Sign in</button>
    </form>
</div>