<?php
header('Content-Type: application/json');
echo json_encode([
    'status' => 'success',
    'message' => 'Registration Successful! Your profile has been submitted successfully.'
]);

