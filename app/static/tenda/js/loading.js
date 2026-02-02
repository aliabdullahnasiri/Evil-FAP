var statusTracker;
var percentage = 0;

function checkStatus() {
  percentage = percentage + 5;
  $(".bg-success").animate({
    width: percentage + "%",
  });

  if (percentage == 100) stop();
}

function startProgress() {
  statusTracker = setInterval(checkStatus, 500);
}

function stop() {
  clearInterval(statusTracker);
  $("#message").html("Update Complete");
  setTimeout(function () {
    $(".spinner-border").hide();
    $("#check").removeClass("d-none").addClass("d-block");
    $("#continue-btn").removeClass("d-none").addClass("d-block");
    $("#progress").hide();
  }, 2000);
}

$(document).ready(startProgress);
