const express = require('express');
const app = express();

app.use(express.json());

let items = [];

// Home Route
app.get('/', (req, res) => {
    res.send("Inventory v2 - Add & Update Stock");
});

// Add Stock
app.post('/add', (req, res) => {
    const item = req.body;
    items.push(item);
    res.send("Item added successfully");
});

// Update Stock
app.put('/update/:index', (req, res) => {
    const index = req.params.index;
    items[index] = req.body;
    res.send("Item updated successfully");
});

app.listen(3000, () => {
    console.log("Server running on port 3000");
});