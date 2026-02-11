<!-- Write a PHP program to demonstrate different string functions. -->

<?php
$str = "Hello World";

echo "Original String: $str <br>";

echo "Length: " . strlen($str) . " <br>";

echo "Uppercase: " . strtoupper($str) . " <br>";

echo "Lowercase: " . strtolower($str) . " <br>";

echo "Word Count: " . str_word_count($str) . " <br>";

echo "Reverse: " . strrev($str) . " <br>";

echo "Position of 'World': " . strpos($str, "World") . " <br>";

echo "Replace World with PHP: " . str_replace("World", "PHP", $str) . " <br>";
?>
