

npm create vite@latest recipe-app -- --template react

cd recipe-app

npm install

npm run dev

npm run dev
git init

git add .

git commit -m "Initial React recipe app setup"
git branch -M main

git remote add origin https://github.com/YOUR_USERNAME/recipe-app.git

git push -u origin main
Build a React recipe finder application using
functional components and React hooks.

Generate reusable components for:
1. Recipe cards
2. Recipe list
3. Recipe details
4. Add recipe form
5. Search bar

Use sample recipe data and responsive CSS.

recipe-app/
│
├── public/
│
├── src/
│   ├── components/
│   │   ├── Header.jsx
│   │   ├── SearchBar.jsx
│   │   ├── RecipeCard.jsx
│   │   ├── RecipeList.jsx
│   │   ├── RecipeDetails.jsx
│   │   └── AddRecipe.jsx
│   │
│   ├── data/
│   │   └── recipes.js
│   │
│   ├── App.jsx
│   ├── App.css
│   ├── index.css
│   └── main.jsx
│
├── package.json
└── index.html

Generate sample recipe data for a React recipe app.

Create 10 recipes from different cuisines.
Each recipe should have:
- Unique ID
- Recipe name
- Category
- Cooking time
- Difficulty level
- Image URL
- Ingredients array
- Preparation instructions

Export the recipes as a JavaScript array.


const recipes = [
  {
    id: 1,
    name: "Chicken Biryani",
    category: "Indian",
    time: "50 minutes",
    difficulty: "Medium",
    image: "https://images.unsplash.com/photo-1563379091339-03246963d96c?w=600",
    ingredients: [
      "Chicken",
      "Basmati rice",
      "Onions",
      "Yogurt",
      "Biryani masala",
      "Mint leaves"
    ],
    instructions:
      "Marinate chicken with yogurt and spices. Cook the rice separately. Layer chicken and rice, then cook on low heat until done."
  },
  {
    id: 2,
    name: "Paneer Butter Masala",
    category: "Indian",
    time: "35 minutes",
    difficulty: "Medium",
    image: "https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=600",
    ingredients: [
      "Paneer",
      "Tomatoes",
      "Butter",
      "Cream",
      "Ginger garlic paste",
      "Indian spices"
    ],
    instructions:
      "Prepare tomato gravy with butter and spices. Add paneer cubes and cream. Simmer until the gravy becomes thick."
  },
  {
    id: 3,
    name: "Margherita Pizza",
    category: "Italian",
    time: "30 minutes",
    difficulty: "Easy",
    image: "https://images.unsplash.com/photo-1579751626657-72bc17010498?w=600",
    ingredients: [
      "Pizza dough",
      "Tomato sauce",
      "Mozzarella cheese",
      "Fresh basil",
      "Olive oil"
    ],
    instructions:
      "Spread tomato sauce over pizza dough. Add mozzarella and basil. Bake until the crust becomes golden."
  },
  {
    id: 4,
    name: "Pasta Alfredo",
    category: "Italian",
    time: "25 minutes",
    difficulty: "Easy",
    image: "https://images.unsplash.com/photo-1645112411341-6c4fd023714a?w=600",
    ingredients: [
      "Pasta",
      "Butter",
      "Cream",
      "Parmesan cheese",
      "Garlic",
      "Black pepper"
    ],
    instructions:
      "Boil pasta. Prepare a sauce using butter, garlic, cream and Parmesan. Mix pasta into the sauce."
  },
  {
    id: 5,
    name: "Chocolate Cake",
    category: "Dessert",
    time: "50 minutes",
    difficulty: "Medium",
    image: "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=600",
    ingredients: [
      "Flour",
      "Cocoa powder",
      "Sugar",
      "Eggs",
      "Butter",
      "Milk"
    ],
    instructions:
      "Mix flour, cocoa, sugar, eggs, butter and milk. Pour into a baking tin and bake until fully cooked."
  },
  {
    id: 6,
    name: "Fresh Fruit Salad",
    category: "Healthy",
    time: "15 minutes",
    difficulty: "Easy",
    image: "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=600",
    ingredients: [
      "Apple",
      "Banana",
      "Orange",
      "Grapes",
      "Pomegranate"
    ],
    instructions:
      "Wash and chop all fruits. Mix them in a bowl and serve chilled."
  },
  {
    id: 7,
    name: "Vegetable Fried Rice",
    category: "Chinese",
    time: "20 minutes",
    difficulty: "Easy",
    image: "https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=600",
    ingredients: [
      "Cooked rice",
      "Carrots",
      "Green peas",
      "Spring onions",
      "Soy sauce"
    ],
    instructions:
      "Stir-fry vegetables in a pan. Add cooked rice and soy sauce. Mix well and serve hot."
  },
  {
    id: 8,
    name: "Grilled Sandwich",
    category: "Snacks",
    time: "15 minutes",
    difficulty: "Easy",
    image: "https://images.unsplash.com/photo-1528735602780-2552fd46c7af?w=600",
    ingredients: [
      "Bread slices",
      "Cheese",
      "Tomatoes",
      "Onions",
      "Butter"
    ],
    instructions:
      "Place vegetables and cheese between bread slices. Apply butter and grill until golden brown."
  },
  {
    id: 9,
    name: "Masala Dosa",
    category: "Indian",
    time: "30 minutes",
    difficulty: "Medium",
    image: "https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=600",
    ingredients: [
      "Dosa batter",
      "Potatoes",
      "Onions",
      "Mustard seeds",
      "Curry leaves"
    ],
    instructions:
      "Prepare spiced potato filling. Spread dosa batter on a hot pan, cook until crisp and fill with potato masala."
  },
  {
    id: 10,
    name: "Vegetable Soup",
    category: "Healthy",
    time: "25 minutes",
    difficulty: "Easy",
    image: "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=600",
    ingredients: [
      "Carrots",
      "Beans",
      "Peas",
      "Onions",
      "Vegetable stock"
    ],
    instructions:
      "Chop vegetables and cook in vegetable stock until tender. Season and serve warm."
  }
];

export default recipes;

Create a responsive recipe application interface
using React.

The interface should include:
- Header with Recipe Finder title
- Search input
- Add Recipe button
- Recipe cards in a grid
- Recipe images
- Recipe names and categories
- Cooking time and difficulty
- View Details button

Use functional React components and CSS.

function Header() {
  return (
    <header className="header">
      <h1>🍽 Recipe Finder</h1>
      <p>Discover and explore delicious recipes</p>
    </header>
  );
}

export default Header;


function SearchBar({ search, setSearch }) {
  return (
    <input
      className="search-input"
      type="search"
      placeholder="Search by recipe, category or ingredient..."
      value={search}
      onChange={(event) => setSearch(event.target.value)}
    />
  );
}

export default SearchBar;

Create a reusable RecipeCard component in React.
Display recipe image, name, category, cooking time,
difficulty and a View Details button.
Pass recipe data through props.

Create a reusable RecipeCard component in React.
Display recipe image, name, category, cooking time,
difficulty and a View Details button.
Pass recipe data through props.


import RecipeCard from "./RecipeCard";

function RecipeList({ recipes, onView }) {
  if (recipes.length === 0) {
    return <p className="no-results">No recipes found.</p>;
  }

  return (
    <div className="recipe-grid">

      {recipes.map((recipe) => (
        <RecipeCard
          key={recipe.id}
          recipe={recipe}
          onView={onView}
        />
      ))}

    </div>
  );
}

export default RecipeList;

Create a React AddRecipe component.

Create a form with fields for:
- Recipe name
- Category
- Cooking time
- Difficulty
- Image URL
- Ingredients
- Preparation instructions

Use React useState.
When the user submits the form,
pass the new recipe to the parent component.
Validate required fields.


import { useState } from "react";

function AddRecipe({ onAdd, onCancel }) {
  const [form, setForm] = useState({
    name: "",
    category: "",
    time: "",
    difficulty: "Easy",
    image: "",
    ingredients: "",
    instructions: ""
  });

  function handleChange(event) {
    const { name, value } = event.target;

    setForm({
      ...form,
      [name]: value
    });
  }

  function handleSubmit(event) {
    event.preventDefault();

    const newRecipe = {
      ...form,
      id: Date.now(),
      ingredients: form.ingredients
        .split("\n")
        .map(item => item.trim())
        .filter(Boolean)
    };

    onAdd(newRecipe);

    setForm({
      name: "",
      category: "",
      time: "",
      difficulty: "Easy",
      image: "",
      ingredients: "",
      instructions: ""
    });
  }

  return (
    <form className="recipe-form" onSubmit={handleSubmit}>

      <h2>Add New Recipe</h2>

      <input
        name="name"
        placeholder="Recipe Name"
        value={form.name}
        onChange={handleChange}
        required
      />

      <input
        name="category"
        placeholder="Recipe Category"
        value={form.category}
        onChange={handleChange}
        required
      />

      <input
        name="time"
        placeholder="Cooking Time"
        value={form.time}
        onChange={handleChange}
        required
      />

      <select
        name="difficulty"
        value={form.difficulty}
        onChange={handleChange}
      >
        <option>Easy</option>
        <option>Medium</option>
        <option>Hard</option>
      </select>

      <input
        name="image"
        placeholder="Image URL"
        value={form.image}
        onChange={handleChange}
      />

      <textarea
        name="ingredients"
        placeholder="Enter ingredients, one per line"
        value={form.ingredients}
        onChange={handleChange}
        required
      />

      <textarea
        name="instructions"
        placeholder="Preparation instructions"
        value={form.instructions}
        onChange={handleChange}
        required
      />

      <button type="submit">Add Recipe</button>

      <button type="button" onClick={onCancel}>
        Cancel
      </button>

    </form>
  );
}

export default AddRecipe;


Create a RecipeDetails React component.

Receive a selected recipe as a prop.
Display the recipe image, title, category,
cooking time, difficulty, ingredients and instructions.
Display a Back button to return to the recipe list.
Use clean responsive CSS.


function RecipeDetails({ recipe, onBack }) {
  if (!recipe) return null;

  return (
    <div className="recipe-details">

      <button onClick={onBack}>
        ← Back to Recipes
      </button>

      <h2>{recipe.name}</h2>

      <img
        src={recipe.image}
        alt={recipe.name}
        className="detail-image"
      />

      <p>
        <strong>Category:</strong> {recipe.category}
      </p>

      <p>
        <strong>Cooking Time:</strong> {recipe.time}
      </p>

      <p>
        <strong>Difficulty:</strong> {recipe.difficulty}
      </p>

      <h3>Ingredients</h3>

      <ul>
        {recipe.ingredients.map((ingredient, index) => (
          <li key={index}>{ingredient}</li>
        ))}
      </ul>

      <h3>Preparation Instructions</h3>

      <p>{recipe.instructions}</p>

    </div>
  );
}

export default RecipeDetails;


Implement real-time recipe search functionality
in React using useState and filter.

Search should work by:
1. Recipe name
2. Recipe category
3. Ingredients

Make the search case-insensitive.
Update the recipe list immediately as the user types.
Display No recipes found when no match exists.


const filteredRecipes = recipes.filter((recipe) => {
  const query = search.toLowerCase().trim();

  return (
    recipe.name.toLowerCase().includes(query) ||

    recipe.category.toLowerCase().includes(query) ||

    recipe.ingredients.some((ingredient) =>
      ingredient.toLowerCase().includes(query)
    )
  );
});


import { useState } from "react";

import recipesData from "./data/recipes";

import Header from "./components/Header";
import SearchBar from "./components/SearchBar";
import RecipeList from "./components/RecipeList";
import AddRecipe from "./components/AddRecipe";
import RecipeDetails from "./components/RecipeDetails";

import "./App.css";

function App() {
  const [recipes, setRecipes] = useState(recipesData);

  const [search, setSearch] = useState("");

  const [showForm, setShowForm] = useState(false);

  const [selectedRecipe, setSelectedRecipe] = useState(null);

  // Search recipes by name, category and ingredients
  const filteredRecipes = recipes.filter((recipe) => {
    const query = search.toLowerCase().trim();

    return (
      recipe.name.toLowerCase().includes(query) ||
      recipe.category.toLowerCase().includes(query) ||
      recipe.ingredients.some((ingredient) =>
        ingredient.toLowerCase().includes(query)
      )
    );
  });

  // Add a new recipe
  function addRecipe(newRecipe) {
    setRecipes((previousRecipes) => [
      ...previousRecipes,
      newRecipe
    ]);

    setShowForm(false);
    setSearch("");
  }

  return (
    <div className="app">

      <Header />

      <main className="container">

        {selectedRecipe ? (

          <RecipeDetails
            recipe={selectedRecipe}
            onBack={() => setSelectedRecipe(null)}
          />

        ) : (

          <>
            <div className="toolbar">

              <SearchBar
                search={search}
                setSearch={setSearch}
              />

              <button
                className="add-button"
                onClick={() => setShowForm(!showForm)}
              >
                + Add Recipe
              </button>

            </div>

            {showForm && (
              <AddRecipe
                onAdd={addRecipe}
                onCancel={() => setShowForm(false)}
              />
            )}

            <h2>Explore Delicious Recipes</h2>

            <p>
              Showing {filteredRecipes.length} recipes
            </p>

            <RecipeList
              recipes={filteredRecipes}
              onView={setSelectedRecipe}
            />

          </>

        )}

      </main>

      <footer>
        <p>Recipe Finder | Developed using React and GitHub Copilot</p>
      </footer>

    </div>
  );
}

export default App;

Generate modern responsive CSS for my React
recipe application.

Use:
- Warm food-inspired colors
- Attractive header
- Responsive recipe card grid
- Rounded recipe images
- Search bar styling
- Add recipe form styling
- Recipe details layout
- Hover effects on buttons
- Mobile responsive design


* {
  box-sizing: border-box;
}

body {
  margin: 0;
  font-family: Arial, sans-serif;
  background: #fffaf5;
  color: #333;
}

.header {
  background: #e76f51;
  color: white;
  text-align: center;
  padding: 35px 15px;
}

.header h1 {
  font-size: 36px;
  margin: 0 0 10px;
}

.container {
  max-width: 1200px;
  margin: auto;
  padding: 30px 20px;
}

.toolbar {
  display: flex;
  gap: 15px;
  margin-bottom: 30px;
}

.search-input {
  flex: 1;
  min-width: 0;
  padding: 13px;
  border: 1px solid #ddd;
  border-radius: 8px;
}

button {
  background: #e76f51;
  color: white;
  border: none;
  border-radius: 7px;
  padding: 12px 18px;
  cursor: pointer;
}

button:hover {
  background: #c9573d;
}

.recipe-grid {
  display: grid;
  grid-template-columns:
    repeat(auto-fit, minmax(250px, 1fr));
  gap: 25px;
  margin-top: 25px;
}

.recipe-card {
  background: white;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 3px 12px rgba(0,0,0,0.08);
}

.recipe-image {
  width: 100%;
  height: 190px;
  object-fit: cover;
}

.recipe-content {
  padding: 18px;
}

.recipe-content h3 {
  margin: 15px 0;
}

.category {
  display: inline-block;
  background: #ffe1d6;
  color: #b84c31;
  padding: 6px 12px;
  border-radius: 20px;
  font-size: 13px;
}

.recipe-form,
.recipe-details {
  background: white;
  padding: 25px;
  border-radius: 12px;
  margin: 25px 0;
  box-shadow: 0 3px 12px rgba(0,0,0,0.08);
}

.recipe-form {
  display: grid;
  gap: 15px;
}

.recipe-form input,
.recipe-form textarea,
.recipe-form select {
  width: 100%;
  padding: 12px;
  border: 1px solid #ddd;
  border-radius: 7px;
  font: inherit;
}

.recipe-form textarea {
  min-height: 100px;
  resize: vertical;
}

.detail-image {
  width: 100%;
  max-width: 500px;
  max-height: 350px;
  object-fit: cover;
  border-radius: 12px;
}

.no-results {
  text-align: center;
  padding: 30px;
}

footer {
  background: #333;
  color: white;
  text-align: center;
  padding: 25px;
  margin-top: 40px;
}

@media (max-width: 600px) {
  .toolbar {
    flex-direction: column;
  }

  .header h1 {
    font-size: 27px;
  }
}



import React from "react";
import ReactDOM from "react-dom/client";

import App from "./App";
import "./index.css";

ReactDOM.createRoot(
  document.getElementById("root")
).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);


html {
  min-width: 320px;
}

body {
  min-width: 320px;
}

button,
input,
textarea,
select {
  font-family: inherit;
}

button:focus-visible,
input:focus-visible,
textarea:focus-visible,
select:focus-visible {
  outline: 2px solid #e76f51;
  outline-offset: 2px;
}

npm create vite@latest recipe-app -- --template react

cd recipe-app

npm install

npm run dev
npm run dev