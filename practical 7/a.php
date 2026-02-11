<!-- Write a PHP program to accept a number from the user and print whether it is prime or not -->

<!DOCTYPE html>
<html>
<head>
    <title>Prime Number Check</title>
</head>
<body>

    <form method="post">
        Enter a number:
        <input type="number" name="num" required>
        <input type="submit" value="Check">
    </form>

    <?php
    if (isset($_POST['num'])) {
        $n = $_POST['num'];
        $count = 0;

        for ($i = 1; $i <= $n; $i++) {
            if ($n % $i == 0) {
                $count++;
            }
        }

        if ($count == 2) {
            echo "<h3>$n is a Prime Number</h3>";
        } else {
            echo "<h3>$n is Not a Prime Number</h3>";
        }
    }
    ?>

</body>
</html>
