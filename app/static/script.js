const MY_WHATSAPP = "2349017938188"; // YOUR NUMBER

function orderProduct(name, price) {
  let message = `Hello MyCloth! 👋\n\nI want to order:\n*${name}*\nPrice: ₦${price.toLocaleString()}`;
  window.open(`https://wa.me/${MY_WHATSAPP}?text=${encodeURIComponent(message)}`, '_blank');
}

// Contact form
document.getElementById('contactform').addEventListener('submit', function(e){
    e.preventDefault();
    document.getElementById('formstatus').innerText = "Message sent! We will contact you soon.";
    this.reset();
});