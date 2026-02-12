// Select buttons
let all = document.querySelector('#all');
let strategy = document.querySelector('#strategy');
let finance = document.querySelector('#finance');
let operation = document.querySelector('#operation');
let technology = document.querySelector('#technology');

// Select containers
let strategyContainer = document.querySelectorAll('.strategy');
let financeContainer = document.querySelectorAll('.finance');
let operationContainer = document.querySelectorAll('.operation');
let technologyContainer = document.querySelectorAll('.technology');

// Save original display values
document.querySelectorAll('.strategy, .finance, .operation, .technology').forEach(el => {
    el.dataset.display = window.getComputedStyle(el).display;
});

// Helper functions
function showElements(elements) {
    elements.forEach(el => el.style.display = el.dataset.display);
}

function hideElements(elements) {
    elements.forEach(el => el.style.display = 'none');
}

// Filter functions
function showAll() {
    showElements(strategyContainer);
    showElements(financeContainer);
    showElements(operationContainer);
    showElements(technologyContainer);
}

// Event listeners
all.addEventListener('click', showAll);

strategy.addEventListener('click', () => {
    showElements(strategyContainer);
    hideElements(financeContainer);
    hideElements(operationContainer);
    hideElements(technologyContainer);
});

finance.addEventListener('click', () => {
    hideElements(strategyContainer);
    showElements(financeContainer);
    hideElements(operationContainer);
    hideElements(technologyContainer);
});

operation.addEventListener('click', () => {
    hideElements(strategyContainer);
    hideElements(financeContainer);
    showElements(operationContainer);
    hideElements(technologyContainer);
});

technology.addEventListener('click', () => {
    hideElements(strategyContainer);
    hideElements(financeContainer);
    hideElements(operationContainer);
    showElements(technologyContainer);
});

// Show all on page load
window.addEventListener('load', showAll);





let general = document.querySelector('#general');
let pricing = document.querySelector('#pricing');
let support = document.querySelector('#support');

let generalContainer = document.querySelector('#generalContainer');
let pricingContainer = document.querySelector('#pricingContainer');
let supportContainer = document.querySelector('#supportContainer');

let tabs = [general, pricing, support];

function setActiveTab(activeTab) {
    tabs.forEach(tab => tab.classList.remove('active'));
    activeTab.classList.add('active');
}

function showGeneral() {
    generalContainer.style.display = 'block';
    pricingContainer.style.display = 'none';
    supportContainer.style.display = 'none';
    setActiveTab(general);
}

function showPricing() {
    generalContainer.style.display = 'none';
    pricingContainer.style.display = 'block';
    supportContainer.style.display = 'none';
    setActiveTab(pricing);
}

function showSupport() {
    generalContainer.style.display = 'none';
    pricingContainer.style.display = 'none';
    supportContainer.style.display = 'block';
    setActiveTab(support);
}

// Show General on page load
window.addEventListener('DOMContentLoaded', showGeneral);

// Click events
general.addEventListener('click', showGeneral);
pricing.addEventListener('click', showPricing);
support.addEventListener('click', showSupport);
