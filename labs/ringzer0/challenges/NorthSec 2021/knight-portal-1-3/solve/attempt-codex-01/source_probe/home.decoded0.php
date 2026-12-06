<?php 
    if(!defined('ALLOW_ACCESS')) {
        echo "Can't access directly."; 
        die();
    }

    if($_SESSION["id"] === 0){
        echo "You need to be signed in to access this page"; 
        die();
    }

    if($_SESSION["id"] === 1){
        echo "<div class=\"alert alert-info\">".file_get_contents("flag2")."</div>";
    }

    $sql = new SQLite3(DB_NAME);
    $sql->enableExceptions(true);
    $availableCameras = array("1b26f36e-9347-468e-b006-3f42bb12c6b7"=>"Castle Entrance", "ca438203-4f73-4b94-a17f-85d4f0fe70ea"=>"Royal Bathroom", "d1f3160f-30ca-4cb4-8b05-1ad16d6554ad"=>"Secret Room");
    if(isset($_POST["submit"], $_POST["first_name"], $_POST["last_name"], $_POST["salary"], $_POST["cameras"], $_POST["notes"])){
        $cameras = array();
        if(preg_match("/[^a-z0-9\.' ]+/i", $_POST["first_name"])){
            $error = "First name contains invalid characters/keywords.";
        }

        if(preg_match("/[^a-z0-9\. ]+/i", $_POST["last_name"])){
            $error = "Last name contains invalid characters/keywords.";
        }

        if(isset($_POST["cameras"])){
            foreach ($_POST["cameras"] as $camera) {
                if(!empty($camera) && !in_array($camera, array_keys($availableCameras))){
                    $error = "Camera must be [".implode(", ", $availableCameras)."].";
                } else {
                    array_push($cameras, $camera);
                }
            }
        }

        if(!isset($error)){
            try{
                $result = $sql->exec("UPDATE knight SET first_name = '".$_POST["first_name"]."', last_name = '".$_POST["last_name"]."', salary = ".intval($_POST["salary"]).", cameras = '".implode(",", $cameras)."', notes = '".SQLite3::escapeString($_POST["notes"])."' WHERE id=".intval($_SESSION["id"]));

                if(!$result){
                    $error = "Update of the profile didn't work.";
                }
            } catch(Exception $e){
                if(isset($_GET["debug"])){
                    $error = $e;
                }
            }
        }
    }

    $results = $sql->query("SELECT * FROM knight WHERE id = 1");
    $knight = $results->fetchArray(SQLITE3_ASSOC);
    if($knight && !empty($knight["cameras"])){
        $knight["cameras"] = explode(",", $knight["cameras"]);
    }
?>
<style type="text/css">
    .home {
        border: 1px solid #aaa;
        background: #fff;
        box-shadow: 0px 0px 20px 10px rgba(0, 0, 0, 0.12);
        padding:30px;
        width: 675px;
        margin: auto;
        position: absolute;
        top: 50%;
        left: 50%;
        -ms-transform: translate(-50%, -50%);
        transform: translate(-50%, -50%);
    }
</style>
<div class="home">
    <form method="POST" action="<?php echo htmlentities($_SERVER['REQUEST_URI']); ?>">
        <h1>Welcome Prince Bubba!</h1>
        <h5>Update your information</h5>
        <p>A quick reminder that this is the portal where you can edit the information about the knight that has access to the kingdom's security cameras. The selected cameras are the ones that the knight has access to.</p>
        <hr>
        <?php if(isset($error) && !empty($error)){ ?><div class="alert alert-danger"><?php echo htmlentities($error); ?></div><?php } ?>
        <div class="form-group">
            <label for="first_name">First Name</label>
            <input type="text" class="form-control" name="first_name" id="first_name" value="<?php echo htmlentities($knight["first_name"])?>">
        </div>
        <div class="form-group">
            <label for="last_name">Last Name</label>
            <input type="text" class="form-control" name="last_name" id="last_name" value="<?php echo htmlentities($knight["last_name"])?>">
        </div>
        <div class="form-group">
            <label for="salary">Goat Pieces</label>
            <input type="text" class="form-control" name="salary" id="salary" value="<?php echo htmlentities($knight["salary"])?>">
        </div>
        <div class="form-group">
            <label for="camera">Cameras</label>
            <select class="form-control" multiple name="cameras[]" id="camera"><?php foreach ($availableCameras as $camera => $location) { ?>
                <option value="<?php echo $camera; ?>"<?php if(in_array($camera, $knight["cameras"])) echo " selected"?>><?php echo htmlentities($location); ?></option>
            <?php } ?></select>
        </div>
        <div class="form-group">
            <label for="notes">Notes</label>
            <textarea class="form-control" name="notes" id="notes"><?php echo htmlentities($knight["notes"])?></textarea>
        </div>
        <button type="submit" class="btn btn-primary" name="submit" value="submit">Submit</button>
    </form>
</div>