 <!-- Write a PHP program to demonstrate different array functions. -->

 <?php
$arr = array("Apple", "Banana", "Mango");

echo "Original Array:<br>";
print_r($arr);

echo "<br>Count: " . count($arr);

array_push($arr, "Orange");
echo "<br>After Push:<br>";
print_r($arr);

array_pop($arr);
echo "<br>After Pop:<br>";
print_r($arr);

sort($arr);
echo "<br>After Sort:<br>";
print_r($arr);

$rev = array_reverse($arr);
echo "<br>Reversed Array:<br>";
print_r($rev);
?>
