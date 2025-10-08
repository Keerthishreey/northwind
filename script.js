const BASE_URL = "http://127.0.0.1:5000";

document.addEventListener("DOMContentLoaded", () => {
  loadAllData();

  document.getElementById("searchBtn")?.addEventListener("click", () => {
    const query = document.getElementById("searchInput").value.trim();
    if (query) searchData(query);
  });

  document.getElementById("resetBtn")?.addEventListener("click", () => {
    document.getElementById("searchInput").value = "";
    loadAllData();
  });
});



  const prodRes = await fetch(`${BASE_URL}/top_products`);
  const prodData = await prodRes.json();
  prodData.forEach(p => {
    productTable.innerHTML += `
      <tr>
        <td>${p.ProductID}</td>
        <td>${p.ProductName}</td>
        <td>${p.Price}</td>
      </tr>`;
  });


async function searchData(query) {
  const customerTable = document.getElementById("customerTableBody");
  const productTable = document.getElementById("topProductsBody");
  customerTable.innerHTML = "";
  productTable.innerHTML = "";

 

  const prodRes = await fetch(`${BASE_URL}/search_product?query=${query}`);
  const prodData = await prodRes.json();

 


  if (prodData.length > 0) {
    prodData.forEach(p => {
      productTable.innerHTML += `
        <tr>
          <td>${p.ProductID}</td>
          <td>${p.ProductName}</td>
          <td>${p.Price}</td>
        </tr>`;
    });
  } else {
    productTable.innerHTML = `<tr><td colspan="3" class="text-center text-muted">No products found</td></tr>`;
  }
}
