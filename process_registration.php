<?php
function validate_email($email) {
    return filter_var($email, FILTER_VALIDATE_EMAIL);
}

if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $username = htmlspecialchars(trim($_POST['username']));
    $email = htmlspecialchars(trim($_POST['email']));
    $mobile = htmlspecialchars(trim($_POST['mobile']));
    $gender = htmlspecialchars(trim($_POST['gender']));
    $dob = htmlspecialchars(trim($_POST['dob']));
    $address = htmlspecialchars(trim($_POST['address']));

    $errors = [];

    // Validate email format
    if (!validate_email($email)) {
        $errors[] = "Invalid email address format.";
    }

    if (count($errors) > 0) {
        echo "<h2>Errors:</h2><ul>";
        foreach ($errors as $error) {
            echo "<li>" . $error . "</li>";
        }
        echo "</ul>";
        echo '<p><a href="event_registration.html">Go back to registration form</a></p>';
        exit;
    }

    echo "<h2>Registration Details</h2>";
    echo "<p><strong>Username:</strong> " . $username . "</p>";
    echo "<p><strong>Email Address:</strong> " . $email . "</p>";
    echo "<p><strong>Mobile Number:</strong> " . $mobile . "</p>";
    echo "<p><strong>Gender:</strong> " . $gender . "</p>";
    echo "<p><strong>Date of Birth:</strong> " . $dob . "</p>";
    echo "<p><strong>Address:</strong> " . nl2br($address) . "</p>";
} else {
    echo "<p>Invalid request method.</p>";
}
?>
