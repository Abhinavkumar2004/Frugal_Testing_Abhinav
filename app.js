const locationData = {
  india: {
    label: "India",
    code: "+91",
    states: {
      maharashtra: {
        label: "Maharashtra",
        cities: ["Mumbai", "Pune", "Nagpur"],
      },
      karnataka: {
        label: "Karnataka",
        cities: ["Bengaluru", "Mysuru", "Mangaluru"],
      },
      delhi: {
        label: "Delhi",
        cities: ["New Delhi", "Dwarka", "Saket"],
      },
    },
  },
  usa: {
    label: "United States",
    code: "+1",
    states: {
      california: {
        label: "California",
        cities: ["Los Angeles", "San Francisco", "San Diego"],
      },
      texas: {
        label: "Texas",
        cities: ["Austin", "Houston", "Dallas"],
      },
      washington: {
        label: "Washington",
        cities: ["Seattle", "Spokane", "Tacoma"],
      },
    },
  },
  australia: {
    label: "Australia",
    code: "+61",
    states: {
      nsw: {
        label: "New South Wales",
        cities: ["Sydney", "Newcastle", "Wollongong"],
      },
      victoria: {
        label: "Victoria",
        cities: ["Melbourne", "Geelong", "Ballarat"],
      },
      queensland: {
        label: "Queensland",
        cities: ["Brisbane", "Gold Coast", "Cairns"],
      },
    },
  },
};

const disposableDomains = [
  "tempmail.com",
  "mailinator.com",
  "10minutemail.com",
  "guerrillamail.com",
];

const form = document.getElementById("registrationForm");
const aggregatedErrors = document.getElementById("aggregatedErrors");
const submitButton = document.getElementById("submitButton");
const resetButton = document.getElementById("resetButton");
const countrySelect = document.getElementById("country");
const stateSelect = document.getElementById("state");
const citySelect = document.getElementById("city");
const passwordInput = document.getElementById("password");
const confirmPasswordInput = document.getElementById("confirmPassword");
const passwordStrengthLabel = document.getElementById("passwordStrength");
const strengthBars = document.querySelectorAll(".strength-bar");
const successModal = document.getElementById("successModal");
const closeModalButton = document.getElementById("closeModalButton");

const fieldErrors = {};
const touchedFields = new Set();
let submitAttempted = false;

const requiredFields = [
  "firstName",
  "lastName",
  "email",
  "phone",
  "gender",
  "country",
  "state",
  "city",
  "password",
  "confirmPassword",
  "terms",
];

const init = () => {
  populateCountries();
  attachListeners();
  updateSubmitState();
};

const populateCountries = () => {
  Object.entries(locationData).forEach(([value, data]) => {
    const option = document.createElement("option");
    option.value = value;
    option.textContent = `${data.label} (${data.code})`;
    countrySelect.appendChild(option);
  });
};

const populateStates = (countryKey) => {
  stateSelect.innerHTML = '<option value="">Select state</option>';
  citySelect.innerHTML = '<option value="">Select city</option>';
  if (!countryKey) return;

  const states = locationData[countryKey].states;
  Object.entries(states).forEach(([value, data]) => {
    const option = document.createElement("option");
    option.value = value;
    option.textContent = data.label;
    stateSelect.appendChild(option);
  });
};

const populateCities = (countryKey, stateKey) => {
  citySelect.innerHTML = '<option value="">Select city</option>';
  if (!countryKey || !stateKey) return;

  const cities = locationData[countryKey].states[stateKey]?.cities ?? [];
  cities.forEach((city) => {
    const option = document.createElement("option");
    option.value = city.toLowerCase().replace(/\s+/g, "-");
    option.textContent = city;
    citySelect.appendChild(option);
  });
};

const attachListeners = () => {
  form.addEventListener("input", handleInput);
  form.addEventListener("change", handleInput);
  form.addEventListener("submit", handleSubmit);
  form.addEventListener("reset", handleReset);

  countrySelect.addEventListener("change", (event) => {
    const value = event.target.value;
    populateStates(value);
    populateCities(null, null);
    validateField("country");
    validateField("state");
    validateField("city");
    validateField("phone");
    updateSubmitState();
  });

  stateSelect.addEventListener("change", (event) => {
    const stateKey = event.target.value;
    const countryKey = countrySelect.value;
    populateCities(countryKey, stateKey);
    validateField("state");
    validateField("city");
    updateSubmitState();
  });

  citySelect.addEventListener("change", () => {
    validateField("city");
    updateSubmitState();
  });

  passwordInput.addEventListener("input", () => {
    updateStrengthMeter(passwordInput.value);
    validateField("password");
    validateField("confirmPassword");
  });

  confirmPasswordInput.addEventListener("input", () => {
    validateField("confirmPassword");
  });

  closeModalButton.addEventListener("click", hideModal);
  successModal.addEventListener("click", (event) => {
    if (event.target === successModal) {
      hideModal();
    }
  });
};

const handleInput = (event) => {
  const fieldName = event.target.name || event.target.id;
  if (!fieldName) return;
  touchedFields.add(fieldName);
  validateField(fieldName);
  if (aggregatedErrors.hidden === false && !submitAttempted) {
    aggregatedErrors.hidden = true;
  }
  updateSubmitState();
};

const handleSubmit = (event) => {
  event.preventDefault();
  submitAttempted = true;
  const isValid = validateForm();
  if (!isValid) {
    renderAggregatedErrors();
    return;
  }

  aggregatedErrors.hidden = true;
  mockSubmit().then(() => {
    showModal();
    form.reset();
    handleReset();
  });
};

const validateForm = () => {
  let allValid = true;
  requiredFields.forEach((field) => {
    const isFieldValid = validateField(field, true);
    if (!isFieldValid) {
      allValid = false;
    }
  });
  updateSubmitState();
  return allValid;
};

const validateField = (fieldName, force = false) => {
  if (!force && !touchedFields.has(fieldName) && !submitAttempted) {
    return true;
  }

  let message = "";
  switch (fieldName) {
    case "firstName":
    case "lastName":
      message = validateRequiredText(fieldName);
      break;
    case "email":
      message = validateEmail();
      break;
    case "phone":
      message = validatePhone();
      break;
    case "gender":
      message = validateGender();
      break;
    case "country":
    case "state":
    case "city":
      message = validateSelect(fieldName);
      break;
    case "password":
      message = validatePassword();
      break;
    case "confirmPassword":
      message = validateConfirmPassword();
      break;
    case "terms":
      message = validateTerms();
      break;
    default:
      message = "";
  }
  setFieldError(fieldName, message);
  return !message;
};

const validateRequiredText = (fieldName) => {
  const input = form.elements[fieldName];
  if (!input || !input.value.trim()) {
    return "This field is required.";
  }
  return "";
};

const validateEmail = () => {
  const { value } = form.elements.email;
  if (!value.trim()) return "Email is required.";

  const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!emailPattern.test(value)) {
    return "Enter a valid email address.";
  }

  const domain = value.split("@")[1].toLowerCase();
  if (disposableDomains.includes(domain)) {
    return "Disposable email domains are not allowed.";
  }
  return "";
};

const validatePhone = () => {
  const input = form.elements.phone;
  const value = input.value.trim();
  if (!value) return "Phone number is required.";

  const countryKey = countrySelect.value;
  if (!countryKey) {
    const localPattern = /^[0-9+\-()\s]{7,}$/;
    if (!localPattern.test(value)) {
      return "Enter a valid phone number.";
    }
    return "";
  }

  const { code } = locationData[countryKey];
  if (!value.startsWith(code)) {
    return `Include your country code (${code}).`;
  }

  const digits = value.replace(/\D/g, "");
  if (digits.length < code.replace(/\D/g, "").length + 7) {
    return "Phone number seems too short.";
  }
  return "";
};

const validateGender = () => {
  const checked = form.querySelector('input[name="gender"]:checked');
  return checked ? "" : "Select a gender option.";
};

const validateSelect = (fieldName) => {
  const select = form.elements[fieldName];
  if (!select || !select.value) {
    return "Please make a selection.";
  }
  if (fieldName === "city" && citySelect.options.length <= 1) {
    return "Select a state first.";
  }
  return "";
};

const validatePassword = () => {
  const value = passwordInput.value;
  if (!value) return "Password is required.";

  const rules = [
    /.{8,}/,
    /[A-Z]/,
    /[a-z]/,
    /[0-9]/,
    /[^A-Za-z0-9]/,
  ];

  const unmet = rules.filter((rule) => !rule.test(value));
  if (unmet.length) {
    return "Password must include upper, lower, number, special characters.";
  }
  return "";
};

const validateConfirmPassword = () => {
  if (!confirmPasswordInput.value) {
    return "Please re-enter the password.";
  }
  if (confirmPasswordInput.value !== passwordInput.value) {
    return "Passwords do not match.";
  }
  return "";
};

const validateTerms = () => {
  const checkbox = form.elements.terms;
  return checkbox.checked ? "" : "You must accept the Terms & Conditions.";
};

const setFieldError = (fieldName, message) => {
  fieldErrors[fieldName] = message;
  const control =
    form.querySelector(`[data-field="${fieldName}"]`) ||
    document.querySelector(`[data-field="${fieldName}"]`);

  if (control) {
    control.classList.toggle("invalid", Boolean(message));
  }

  if (fieldName === "gender") {
    document.getElementById("genderError").textContent = message || "";
  } else if (fieldName === "terms") {
    document.getElementById("termsError").textContent = message || "";
    const termsLabel = document.querySelector(".terms");
    termsLabel.classList.toggle("invalid", Boolean(message));
  } else {
    const errorEl = document.getElementById(`${fieldName}Error`);
    if (errorEl) {
      errorEl.textContent = message || "";
    }
  }
};

const updateStrengthMeter = (password) => {
  const tests = [
    /.{8,}/.test(password),
    /(?=.*[A-Z])/.test(password) && /(?=.*[a-z])/.test(password),
    /(?=.*\d)(?=.*[^A-Za-z\d])/.test(password),
  ];

  strengthBars.forEach((bar, index) => {
    bar.classList.toggle("active", tests[index]);
  });

  const strengthScore = tests.filter(Boolean).length;
  let strengthText = "Strength: —";
  if (password.length) {
    if (strengthScore <= 1) {
      strengthText = "Strength: Weak";
    } else if (strengthScore === 2) {
      strengthText = "Strength: Medium";
    } else {
      strengthText = "Strength: Strong";
    }
  }

  passwordStrengthLabel.textContent = strengthText;
};

const updateSubmitState = () => {
  const hasErrors = requiredFields.some((field) => fieldErrors[field]);
  const hasEmptyRequired = requiredFields.some((field) => !fieldIsFilled(field));
  submitButton.disabled = hasErrors || hasEmptyRequired;
};

const fieldIsFilled = (field) => {
  if (field === "gender") {
    return Boolean(form.querySelector('input[name="gender"]:checked'));
  }
  if (field === "terms") {
    return form.elements.terms.checked;
  }
  const element = form.elements[field];
  return element ? Boolean(element.value.trim()) : false;
};

const renderAggregatedErrors = () => {
  const messages = Object.entries(fieldErrors)
    .filter(([, message]) => message)
    .map(
      ([field, message]) =>
        `<li><strong>${toTitle(field)}:</strong> ${message}</li>`
    );

  if (!messages.length) {
    aggregatedErrors.hidden = true;
    return;
  }
  aggregatedErrors.innerHTML = `
    <p>There were issues with your submission:</p>
    <ul>${messages.join("")}</ul>
  `;
  aggregatedErrors.hidden = false;
  aggregatedErrors.focus?.();
};

const toTitle = (field) =>
  field
    .replace(/([A-Z])/g, " $1")
    .replace(/^./, (char) => char.toUpperCase());

const mockSubmit = () =>
  new Promise((resolve) => {
    submitButton.textContent = "Submitting...";
    submitButton.disabled = true;
    setTimeout(() => {
      submitButton.textContent = "Submit";
      resolve();
    }, 900);
  });

const showModal = () => {
  successModal.classList.remove("hidden");
  closeModalButton.focus();
};

const hideModal = () => {
  successModal.classList.add("hidden");
  submitAttempted = false;
};

const handleReset = () => {
  setTimeout(() => {
    populateStates(null);
    populateCities(null, null);
    Object.keys(fieldErrors).forEach((key) => setFieldError(key, ""));
    aggregatedErrors.hidden = true;
    touchedFields.clear();
    submitAttempted = false;
    updateStrengthMeter("");
    updateSubmitState();
  }, 0);
};

document.addEventListener("DOMContentLoaded", () => {
  init();
  window.__registrationReady = true;
});

