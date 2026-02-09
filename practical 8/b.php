<!-- Write a PHP program to demonstrate different string functions. -->

<?php
$str = "Hello World";

echo "Original String: $str\n";

echo "Length: " . strlen($str) . "\n";

echo "Uppercase: " . strtoupper($str) . "\n";

echo "Lowercase: " . strtolower($str) . "\n";

echo "Word Count: " . str_word_count($str) . "\n";

echo "Reverse: " . strrev($str) . "\n";

echo "Position of 'World': " . strpos($str, "World") . "\n";

echo "Replace World with PHP: " . str_replace("World", "PHP", $str) . "\n";
?>
