// ========================================
// VoiceCart AI - Frontend JavaScript
// Step 4E: Real Voice Command
// ========================================

const voiceButton = document.getElementById("voiceButton");
const recognizedCommand = document.getElementById("recognizedCommand");
const shoppingList = document.getElementById("shoppingList");

voiceButton.addEventListener("click", async function () {

    // Update button
    voiceButton.textContent = "🎤 Listening...";
    voiceButton.disabled = true;

    recognizedCommand.textContent =
        "Listening... Please speak your command.";

    try {

        // Call FastAPI voice endpoint
        const response = await fetch(
            "http://127.0.0.1:8000/voice-command",
            {
                method: "POST"
            }
        );

        // Check server response
        if (!response.ok) {
            throw new Error(
                "Server returned status " + response.status
            );
        }

        // Convert response to JSON
        const data = await response.json();

        console.log("VoiceCart Response:", data);

        // Display recognized speech
        if (data.recognized_text) {

            recognizedCommand.textContent =
                "Command: " + data.recognized_text;

        } else {

            recognizedCommand.textContent =
                data.message || "No command recognized.";

        }

        // Update shopping list
        updateShoppingList(data.shopping_list);

    } catch (error) {

        console.error("VoiceCart Error:", error);

        recognizedCommand.textContent =
            "Could not connect to VoiceCart API.";

    } finally {

        // Restore button
        voiceButton.textContent =
            "🎤 Start Listening";

        voiceButton.disabled = false;
    }
});


// ========================================
// Display Shopping List
// ========================================

function updateShoppingList(items) {

    shoppingList.innerHTML = "";

    if (!items || items.length === 0) {

        const emptyMessage = document.createElement("p");

        emptyMessage.className = "empty-message";

        emptyMessage.textContent =
            "No items in shopping list.";

        shoppingList.appendChild(emptyMessage);

        return;
    }

    items.forEach(function (item) {

        // ==============================
        // Main item card
        // ==============================

        const itemCard = document.createElement("div");

        itemCard.className = "shopping-item";


        // ==============================
        // Item information
        // ==============================

        const itemInfo = document.createElement("div");

        itemInfo.className = "item-info";


        // Item name
        const itemName = document.createElement("div");

        itemName.className = "item-name";

        itemName.textContent =
            "🛒 " + item.item;


        // Quantity
        const itemDetails = document.createElement("div");

        itemDetails.className = "item-details";

        itemDetails.textContent =
            `${item.quantity} ${item.unit}`;


        // Category
        const category = document.createElement("span");

        category.className = "category";

        category.textContent =
            item.category;


        // Add information
        itemInfo.appendChild(itemName);

        itemInfo.appendChild(itemDetails);

        itemInfo.appendChild(category);


        // ==============================
        // Buttons
        // ==============================

        const buttonContainer =
            document.createElement("div");

        buttonContainer.className =
            "item-buttons";


        // Update button
        const updateButton =
            document.createElement("button");

        updateButton.textContent = "✏️";

        updateButton.className =
            "update-button";


        updateButton.addEventListener(
            "click",
            function () {

                updateItem(item);
            }
        );


        // Remove button
        const removeButton =
            document.createElement("button");

        removeButton.textContent = "🗑️";

        removeButton.className =
            "remove-button";


        removeButton.addEventListener(
            "click",
            function () {

                removeItem(item.item);
            }
        );


        // Add buttons
        buttonContainer.appendChild(updateButton);

        buttonContainer.appendChild(removeButton);


        // ==============================
        // Add everything to card
        // ==============================

        itemCard.appendChild(itemInfo);

        itemCard.appendChild(buttonContainer);

        shoppingList.appendChild(itemCard);
    });
}
async function removeItem(itemName) {

    const confirmed =
        confirm(`Remove ${itemName} from your shopping list?`);

    if (!confirmed) {
        return;
    }

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/command",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    text: `Remove ${itemName}`
                })
            }
        );


        const data = await response.json();

        console.log("Remove response:", data);


        if (!response.ok) {

            throw new Error(
                "Server error: " + response.status
            );
        }


        // Update the frontend
        updateShoppingList(data.shopping_list);


        recognizedCommand.textContent =
            data.message;

    }

    catch (error) {

        console.error(
            "Remove error:",
            error
        );

        recognizedCommand.textContent =
            "Could not remove item.";
    }
}
async function updateItem(item) {

    const newQuantity =
        prompt(
            `Enter new quantity for ${item.item}:`,
            item.quantity
        );


    // User pressed Cancel
    if (newQuantity === null) {
        return;
    }


    // Convert to number
    const quantity =
        Number(newQuantity);


    // Validate quantity
    if (
        !Number.isInteger(quantity) ||
        quantity <= 0
    ) {

        alert(
            "Please enter a valid positive number."
        );

        return;
    }


    try {

        const response = await fetch(
            "http://127.0.0.1:8000/command",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    text:
                        `Update ${item.item} to ${quantity} ${item.unit}`
                })
            }
        );


        const data =
            await response.json();


        console.log(
            "Update response:",
            data
        );


        if (!response.ok) {

            throw new Error(
                "Server error: " + response.status
            );
        }


        // Update frontend
        updateShoppingList(
            data.shopping_list
        );


        recognizedCommand.textContent =
            data.message;

    }

    catch (error) {

        console.error(
            "Update error:",
            error
        );

        recognizedCommand.textContent =
            "Could not update item.";
    }
}