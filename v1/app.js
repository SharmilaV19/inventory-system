const express = require('express');
const app = express();

app.use(express.json());

let items = [];

app.get('/', (req, res) => {
    res.send("Inventory v1 - Add Stock");
});

app.post('/add', (req, res) => {
    const item = req.body;
    items.push(item);
    res.send("Item added successfully");
});

app.listen(3000, () => {
    console.log("Server running on port 3000");
});