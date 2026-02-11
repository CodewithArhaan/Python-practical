<!-- Write a PHP program to display the following Binary Pyramid:
1
0 1
1 0 1
0 1 0 1
1 0 1 0 1 -->

<?php
for ($i = 1; $i <= 5; $i++) {
    for ($j = 1; $j <= $i; $j++) {
        if (($i + $j) % 2 == 0)
            echo "0 ";
        else
            echo "1 ";
    }
    echo "<br>";
}
?>
