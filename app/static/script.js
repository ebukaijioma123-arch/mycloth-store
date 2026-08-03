const API_BASE_URL = ""; // same-origin, since Flask serves both frontend and API

function orderProduct(jumiaUrl) {
  window.open(jumiaUrl, '_blank');
}

function buildProductCard(product) {
  const card = document.createElement('div');
  card.className = 'product';

  const image = product.image_url
    ? `<img src="${product.image_url}" alt="${product.name}">`
    : '';

  card.innerHTML = `
    ${image}
    <h3>${product.name}</h3>
    <p class="price">₦${product.price.toLocaleString()}</p>
    <button data-jumia-url="${product.jumia_url || ''}">
      Order on Jumia
    </button>
  `;

  card.querySelector('button').addEventListener('click', (e) => {
    const jumiaUrl = e.target.dataset.jumiaUrl;
    if (jumiaUrl) {
      orderProduct(jumiaUrl);
    } else {
      alert('This product is not yet available on Jumia.');
    }
  });

  return card;
}

async function loadProducts() {
  const grid = document.getElementById('product-grid');
  try {
    const response = await fetch(`${API_BASE_URL}/api/products`);
    if (!response.ok) throw new Error('Failed to load products');

    const products = await response.json();
    grid.innerHTML = '';

    products.forEach((product) => {
      grid.appendChild(buildProductCard(product));
    });
  } catch (error) {
    grid.innerHTML = '<p style="color: #FFD700;">Unable to load products right now. Please try again later.</p>';
    console.error(error);
  }
}

async function submitContactForm(event) {
  event.preventDefault();

  const payload = {
    name: document.getElementById('name').value,
    email: document.getElementById('email').value,
    phone: document.getElementById('phone').value,
    message: document.getElementById('message').value,
  };

  const statusEl = document.getElementById('formstatus');

  try {
    const response = await fetch(`${API_BASE_URL}/api/contact`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.error || 'Something went wrong.');
    }

    statusEl.innerText = 'Message sent! We will contact you soon.';
    event.target.reset();
  } catch (error) {
    statusEl.innerText = `Error: ${error.message}`;
  }
}

document.addEventListener('DOMContentLoaded', () => {
  loadProducts();
  document.getElementById('contactform').addEventListener('submit', submitContactForm);
});