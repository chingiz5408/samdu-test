function openFeedbackModal(btn) {
    const testId = btn.getAttribute("data-id");

    document.getElementById("modal_test_id").value = testId;
    console.log(testId);
    document.getElementById("importtests").style.display = "flex";
}
