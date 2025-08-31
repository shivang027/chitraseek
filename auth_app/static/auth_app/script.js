document.getElementById('fileInput').addEventListener('change', function (event) {
    const file = event.target.files[0];
    const fileNameDisplay = document.getElementById('fileNameDisplay');
  
    if (file) {
      // Check file type
      const allowedTypes = ['image/jpeg', 'image/png', 'image/jpg'];
      if (!allowedTypes.includes(file.type)) {
        alert('Only JPEG, PNG, and JPG files are allowed.');
        event.target.value = ''; // Clear the input
        fileNameDisplay.textContent = '';
        return;
      }
  
      // Check file size (15 MB limit)
      if (file.size > 15 * 1024 * 1024) {
        alert('File size exceeds 15 MB.');
        event.target.value = ''; // Clear the input
        fileNameDisplay.textContent = '';
        return;
      }
  
      // Display the file name
      fileNameDisplay.textContent = `Uploaded File: ${file.name}`;
    } else {
      fileNameDisplay.textContent = '';
    }
  });
  
  // VANTA.NET({
  //           el: "body", // Apply effect to the entire body
  //           mouseControls: false,
  //           touchControls: false,
  //           gyroControls: false,
  //           minHeight: 200.00,
  //           minWidth: 200.00,
  //           scale: 1.00,
  //           scaleMobile: 1.00,
  //           color: 0xff4500, // Customize color (change as needed)
  //           backgroundColor: 0x000000, // Set background color
  //           points: 8.00, // Adjust net density
  //           maxDistance: 20.00
  //       });


document.querySelector(".save-button").addEventListener("click", function() {
    let fileInput = document.getElementById("fileInput").files[0];
    if (!fileInput) {
        alert("Please select a file first!");
        return;
    }

    // Store file in sessionStorage so we can send it from loading page
    let reader = new FileReader();
    reader.onload = function(e) {
        sessionStorage.setItem("faceImage", e.target.result);
        window.location.href = "/loading";  // Django route for loading page
    };
    reader.readAsDataURL(fileInput);
});
