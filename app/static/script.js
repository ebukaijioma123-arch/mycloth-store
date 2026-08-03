const MY_WHATSAPP = "2349017938188"; // YOUR NUMBER
const API_BASE_URL = ""; // same-origin, since Flask serves both frontend and API

function orderProduct(name, price) {
  const message = `Hello MyCloth! 👋\n\nI want to order:\n*${name}*\nPrice: ₦${price.toLocaleString()}`;
  window.open(`https://wa.me/${MY_WHATSAPP}?text=${encodeURIComponent(message)}`, '_blank');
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
    <button data-name="${product.name}" data-price="${product.price}">
      Order on WhatsApp
    </button>
  `;

  card.querySelector('button').addEventListener('click', (e) => {
    const { name, price } = e.target.dataset;
    orderProduct(name, Number(price));
  });

  return card;
}

async function loadProducts() {
  const grid = document.getElementById('product-grid');
  try {
    const response = await fetch(`${API_BASE_URL}/api/products`);
    if (!response.ok) throw new Error('Failed to load products');

    const products = await response.json();
    grid.innerHTML = ''; // clear any placeholder content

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