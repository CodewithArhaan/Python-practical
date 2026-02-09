 <!-- Write a PHP program to demonstrate different array functions. -->

 <?php
$arr = array("Apple", "Banana", "Mango");

echo "Original Array:\n";
print_r($arr);

echo "\nCount: " . count($arr);

array_push($arr, "Orange");
echo "\nAfter Push:\n";
print_r($arr);

array_pop($arr);
echo "\nAfter Pop:\n";
print_r($arr);

sort($arr);
echo "\nAfter Sort:\n";
print_r($arr);

$rev = array_reverse($arr);
echo "\nReversed Array:\n";
print_r($rev);
?>
