// ==========================================================
// SHOPZONE - ONLINE SHOPPING APPLICATION
// JAVASCRIPT FILE
// ==========================================================


// ==========================================================
// 1. WAIT FOR THE PAGE TO LOAD
// ==========================================================

document.addEventListener("DOMContentLoaded", function () {

    console.log("ShopZone Online Shopping App Loaded Successfully");

    initializeFlashMessages();
    initializeProductSearch();
    initializeProductCards();
    initializePaymentOptions();
    initializeCheckoutForm();
    initializeRegistrationForm();
    initializeCartButtons();
    initializeQuantityButtons();
    initializeScrollButton();

});


// ==========================================================
// 2. FLASH MESSAGE AUTO HIDE
// ==========================================================

function initializeFlashMessages() {

    const flashMessages = document.querySelectorAll(".flash");

    flashMessages.forEach(function (message) {

        // Add smooth transition
        message.style.transition = "all 0.5s ease";

        // Hide after 4 seconds
        setTimeout(function () {

            message.style.opacity = "0";
            message.style.transform = "translateY(-20px)";

            // Remove from page
            setTimeout(function () {

                message.remove();

            }, 500);

        }, 4000);

    });

}


// ==========================================================
// 3. PRODUCT SEARCH
// ==========================================================

function initializeProductSearch() {

    const searchInput = document.querySelector(
        ".search-form input[name='search']"
    );

    if (!searchInput) {
        return;
    }

    searchInput.addEventListener("input", function () {

        const searchValue =
            searchInput.value.toLowerCase().trim();

        const productCards =
            document.querySelectorAll(".product-card");

        productCards.forEach(function (card) {

            const productName =
                card.querySelector("h3");

            const description =
                card.querySelector(".description");

            if (!productName) {
                return;
            }

            const nameText =
                productName.textContent.toLowerCase();

            const descriptionText =
                description
                    ? description.textContent.toLowerCase()
                    : "";

            if (
                nameText.includes(searchValue) ||
                descriptionText.includes(searchValue)
            ) {

                card.style.display = "block";

            } else {

                card.style.display = "none";

            }

        });

    });

}


// ==========================================================
// 4. PRODUCT CARD ANIMATION
// ==========================================================

function initializeProductCards() {

    const productCards =
        document.querySelectorAll(".product-card");

    productCards.forEach(function (card, index) {

        card.style.opacity = "0";

        card.style.transform =
            "translateY(30px)";

        card.style.transition =
            "all 0.6s ease";

        setTimeout(function () {

            card.style.opacity = "1";

            card.style.transform =
                "translateY(0)";

        }, index * 100);

    });

}


// ==========================================================
// 5. ADD TO CART BUTTON
// ==========================================================

function initializeCartButtons() {

    const cartButtons =
        document.querySelectorAll(".cart-button");

    cartButtons.forEach(function (button) {

        button.addEventListener("click", function () {

            const originalText =
                button.textContent;

            button.textContent =
                "Adding...";

            button.style.pointerEvents =
                "none";

            setTimeout(function () {

                button.textContent =
                    originalText;

                button.style.pointerEvents =
                    "auto";

            }, 1000);

        });

    });

}


// ==========================================================
// 6. SHOW CART NOTIFICATION
// ==========================================================

function showCartNotification(productName) {

    const notification =
        document.createElement("div");

    notification.className =
        "cart-notification";

    notification.innerHTML = `
        <strong>Product Added!</strong>
        <p>${productName} has been added to your cart.</p>
    `;

    // Notification style
    notification.style.position =
        "fixed";

    notification.style.top =
        "90px";

    notification.style.right =
        "20px";

    notification.style.background =
        "#16a34a";

    notification.style.color =
        "white";

    notification.style.padding =
        "15px 25px";

    notification.style.borderRadius =
        "8px";

    notification.style.boxShadow =
        "0 5px 20px rgba(0,0,0,0.2)";

    notification.style.zIndex =
        "9999";

    notification.style.transition =
        "all 0.4s ease";

    document.body.appendChild(
        notification
    );

    setTimeout(function () {

        notification.style.opacity =
            "0";

        notification.style.transform =
            "translateX(100px)";

    }, 2500);

    setTimeout(function () {

        notification.remove();

    }, 3000);

}


// ==========================================================
// 7. QUANTITY BUTTONS
// ==========================================================

function initializeQuantityButtons() {

    const quantityControls =
        document.querySelectorAll(
            ".quantity-control"
        );

    quantityControls.forEach(
        function (control) {

            const links =
                control.querySelectorAll("a");

            links.forEach(
                function (link) {

                    link.addEventListener(
                        "click",
                        function () {

                            link.style.opacity =
                                "0.5";

                        }
                    );

                }
            );

        }
    );

}


// ==========================================================
// 8. PAYMENT METHOD SELECTION
// ==========================================================

function initializePaymentOptions() {

    const paymentOptions =
        document.querySelectorAll(
            ".payment-option"
        );

    if (
        paymentOptions.length === 0
    ) {

        return;

    }

    paymentOptions.forEach(
        function (option) {

            option.addEventListener(
                "click",
                function () {

                    // Remove active style
                    paymentOptions.forEach(
                        function (item) {

                            item.style.borderColor =
                                "#dddddd";

                            item.style.backgroundColor =
                                "#ffffff";

                            item.style.transform =
                                "scale(1)";

                        }
                    );


                    // Add active style
                    option.style.borderColor =
                        "#ff5a1f";

                    option.style.backgroundColor =
                        "#fff7ed";

                    option.style.transform =
                        "scale(1.02)";


                    // Select radio button
                    const radio =
                        option.querySelector(
                            "input[type='radio']"
                        );

                    if (radio) {

                        radio.checked =
                            true;

                    }

                }
            );

        }
    );

}


// ==========================================================
// 9. CHECKOUT FORM VALIDATION
// ==========================================================

function initializeCheckoutForm() {

    const checkoutForm =
        document.querySelector(
            ".checkout-form"
        );

    if (!checkoutForm) {

        return;

    }

    checkoutForm.addEventListener(
        "submit",
        function (event) {

            const customerName =
                checkoutForm.querySelector(
                    "input[name='customer_name']"
                );

            const phone =
                checkoutForm.querySelector(
                    "input[name='phone']"
                );

            const address =
                checkoutForm.querySelector(
                    "textarea[name='address']"
                );

            const city =
                checkoutForm.querySelector(
                    "input[name='city']"
                );

            const pincode =
                checkoutForm.querySelector(
                    "input[name='pincode']"
                );


            // Check customer name
            if (
                customerName.value.trim()
                    .length < 3
            ) {

                event.preventDefault();

                alert(
                    "Please enter a valid full name."
                );

                customerName.focus();

                return;

            }


            // Check phone number
            const phonePattern =
                /^[6-9][0-9]{9}$/;


            if (
                !phonePattern.test(
                    phone.value.trim()
                )
            ) {

                event.preventDefault();

                alert(
                    "Please enter a valid 10-digit Indian mobile number."
                );

                phone.focus();

                return;

            }


            // Check address
            if (
                address.value.trim()
                    .length < 10
            ) {

                event.preventDefault();

                alert(
                    "Please enter your complete delivery address."
                );

                address.focus();

                return;

            }


            // Check city
            if (
                city.value.trim()
                    .length < 2
            ) {

                event.preventDefault();

                alert(
                    "Please enter a valid city."
                );

                city.focus();

                return;

            }


            // Check PIN code
            const pincodePattern =
                /^[1-9][0-9]{5}$/;


            if (
                !pincodePattern.test(
                    pincode.value.trim()
                )
            ) {

                event.preventDefault();

                alert(
                    "Please enter a valid 6-digit PIN code."
                );

                pincode.focus();

                return;

            }


            // Order processing button
            const orderButton =
                checkoutForm.querySelector(
                    ".place-order-button"
                );


            if (orderButton) {

                orderButton.innerHTML =
                    "Processing Order...";

                orderButton.disabled =
                    true;

            }

        }
    );

}


// ==========================================================
// 10. REGISTRATION PASSWORD VALIDATION
// ==========================================================

function initializeRegistrationForm() {

    const password =
        document.querySelector(
            "input[name='password']"
        );

    const confirmPassword =
        document.querySelector(
            "input[name='confirm_password']"
        );

    if (
        !password ||
        !confirmPassword
    ) {

        return;

    }


    confirmPassword.addEventListener(
        "input",
        function () {

            if (
                password.value ===
                confirmPassword.value
            ) {

                confirmPassword.style
                    .borderColor =
                    "#16a34a";

            } else {

                confirmPassword.style
                    .borderColor =
                    "#dc2626";

            }

        }
    );


    const form =
        confirmPassword.closest("form");


    if (form) {

        form.addEventListener(
            "submit",
            function (event) {

                if (
                    password.value.length <
                    6
                ) {

                    event.preventDefault();

                    alert(
                        "Password must contain at least 6 characters."
                    );

                    password.focus();

                    return;

                }


                if (
                    password.value !==
                    confirmPassword.value
                ) {

                    event.preventDefault();

                    alert(
                        "Password and Confirm Password do not match."
                    );

                    confirmPassword.focus();

                }

            }
        );

    }

}


// ==========================================================
// 11. PRODUCT FILTER BY CATEGORY
// ==========================================================

function filterProductsByCategory(
    category
) {

    const productCards =
        document.querySelectorAll(
            ".product-card"
        );


    productCards.forEach(
        function (card) {

            const categoryElement =
                card.querySelector(
                    ".category-badge"
                );


            if (!categoryElement) {

                return;

            }


            const productCategory =
                categoryElement
                    .textContent
                    .trim()
                    .toLowerCase();


            if (
                category.toLowerCase()
                === "all"
            ) {

                card.style.display =
                    "block";

            } else if (
                productCategory ===
                category.toLowerCase()
            ) {

                card.style.display =
                    "block";

            } else {

                card.style.display =
                    "none";

            }

        }
    );

}


// ==========================================================
// 12. PRICE FORMATTER
// ==========================================================

function formatCurrency(
    amount
) {

    return new Intl.NumberFormat(
        "en-IN",
        {

            style:
                "currency",

            currency:
                "INR",

            maximumFractionDigits:
                2

        }

    ).format(
        amount
    );

}


// ==========================================================
// 13. CONFIRM PRODUCT DELETE
// ==========================================================

function confirmDeleteProduct(
    productName
) {

    return confirm(
        "Are you sure you want to delete " +
        productName +
        "?"
    );

}


// ==========================================================
// 14. CONFIRM LOGOUT
// ==========================================================

function confirmLogout() {

    return confirm(
        "Are you sure you want to logout?"
    );

}


// ==========================================================
// 15. SCROLL TO PRODUCTS
// ==========================================================

function scrollToProducts() {

    const productSection =
        document.getElementById(
            "products"
        );

    if (productSection) {

        productSection.scrollIntoView(
            {

                behavior:
                    "smooth"

            }
        );

    }

}


// ==========================================================
// 16. SCROLL TO TOP BUTTON
// ==========================================================

function initializeScrollButton() {

    const button =
        document.createElement(
            "button"
        );

    button.innerHTML =
        "↑";

    button.id =
        "scrollTopButton";

    button.title =
        "Go to top";


    button.style.position =
        "fixed";

    button.style.right =
        "25px";

    button.style.bottom =
        "25px";

    button.style.width =
        "50px";

    button.style.height =
        "50px";

    button.style.border =
        "none";

    button.style.borderRadius =
        "50%";

    button.style.background =
        "#ff5a1f";

    button.style.color =
        "white";

    button.style.fontSize =
        "24px";

    button.style.cursor =
        "pointer";

    button.style.display =
        "none";

    button.style.zIndex =
        "9999";

    button.style.boxShadow =
        "0 5px 15px rgba(0,0,0,0.2)";


    document.body.appendChild(
        button
    );


    window.addEventListener(
        "scroll",
        function () {

            if (
                window.scrollY >
                400
            ) {

                button.style.display =
                    "block";

            } else {

                button.style.display =
                    "none";

            }

        }
    );


    button.addEventListener(
        "click",
        function () {

            window.scrollTo(
                {

                    top:
                        0,

                    behavior:
                        "smooth"

                }
            );

        }
    );

}


// ==========================================================
// 17. SEARCH FORM VALIDATION
// ==========================================================

const searchForm =
    document.querySelector(
        ".search-form"
    );


if (searchForm) {

    searchForm.addEventListener(
        "submit",
        function (event) {

            const searchInput =
                searchForm.querySelector(
                    "input[name='search']"
                );


            if (
                searchInput.value.trim()
                === ""
            ) {

                // Allow empty search to show all products
                searchInput.value =
                    "";

            }

        }
    );

}


// ==========================================================
// 18. ADMIN PRODUCT FORM VALIDATION
// ==========================================================

const productForm =
    document.querySelector(
        ".product-form"
    );


if (productForm) {

    productForm.addEventListener(
        "submit",
        function (event) {

            const price =
                productForm.querySelector(
                    "input[name='price']"
                );

            const stock =
                productForm.querySelector(
                    "input[name='stock']"
                );


            if (
                Number(price.value) <=
                0
            ) {

                event.preventDefault();

                alert(
                    "Product price must be greater than ₹0."
                );

                price.focus();

                return;

            }


            if (
                Number(stock.value) <
                0
            ) {

                event.preventDefault();

                alert(
                    "Stock cannot be negative."
                );

                stock.focus();

            }

        }
    );

}


// ==========================================================
// 19. PREVENT MULTIPLE FORM SUBMISSIONS
// ==========================================================

const allForms =
    document.querySelectorAll(
        "form"
    );


allForms.forEach(
    function (form) {

        form.addEventListener(
            "submit",
            function () {

                const submitButton =
                    form.querySelector(
                        "button[type='submit']"
                    );


                if (submitButton) {

                    setTimeout(
                        function () {

                            submitButton.disabled =
                                true;

                        },
                        100
                    );

                }

            }
        );

    }
);


// ==========================================================
// 20. ONLINE / OFFLINE STATUS
// ==========================================================

window.addEventListener(
    "offline",
    function () {

        alert(
            "You are offline. Please check your internet connection."
        );

    }
);


window.addEventListener(
    "online",
    function () {

        console.log(
            "Internet connection restored."
        );

    }
);