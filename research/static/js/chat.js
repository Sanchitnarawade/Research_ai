function startResearch() {

    let company = document.getElementById("companyInput").value;

    $("#progressBox").show();
    $("#reportBox").hide();

    $.ajax({
        url: "/research/",
        method: "POST",
        data: {
            company: company
        },
        success: function(response) {

            $("#progressBox").hide();
            $("#reportBox").show();

            $("#reportContent").html(`
                <p><b>Name:</b> ${response.name}</p>
                <p><b>Website:</b> ${response.website}</p>
                <p><b>Phone:</b> ${response.phone}</p>
                <p><b>Address:</b> ${response.address}</p>
            `);
        }
    });
}