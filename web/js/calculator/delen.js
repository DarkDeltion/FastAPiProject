const num1 = document.getElementById("num1");
const num2 = document.getElementById("num2");
const submit = document.getElementById("calcsubmit");
const result = document.getElementById("result");

submit.addEventListener("click", async function () {
  const a = parseFloat(num1.value);
  const b = parseFloat(num2.value);

  if (isNaN(a) || isNaN(b)) {
    result.textContent = "Please enter valid numbers.";
    return;
  }

  try {
    const response = await fetch(`http://127.0.0.1:8000/calculator/delen?a=${a}&b=${b}`, {
      method: "GET",
      headers: { "accept": "application/json" }
    });

    const data = await response.json();
    result.textContent = data.result ?? data;
  } catch (err) {
    result.textContent = "Error connecting to the API.";
    console.error(err);
  }
});