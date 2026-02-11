<!-- Write a PHP Program to accept a number from the user and print it

factorial. -->

<!DOCTYPE html>
<html>
<head>
    <title>Factorial Program</title>
</head>
<body>

    <form method="post">
        Enter a number:
        <input type="number" name="num" required>
        <input type="submit" value="Find Factorial">
    </form>

    <?php
    if (isset($_POST['num'])) {
        $n = $_POST['num'];
        $fact = 1;

        for ($i = 1; $i <= $n; $i++) {
            $fact = $fact * $i;
        }

        echo "<h3>Factorial of $n is: $fact</h3>";
    }
    ?>

</body>
</html>
