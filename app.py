import os
from flask import Flask, render_template, request, jsonify, redirect, url_for
from recipe_scrapers import scrape_me
import json
import uuid
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'dev-secret-key-change-me')

# Stripe config (set these in a .env file)
STRIPE_SECRET_KEY = os.getenv('STRIPE_SECRET_KEY', '')
STRIPE_PUBLISHABLE_KEY = os.getenv('STRIPE_PUBLISHABLE_KEY', '')
STRIPE_PRICE_ID = os.getenv('STRIPE_PRICE_ID', '')  # Lifetime unlock price ID
DOMAIN = os.getenv('DOMAIN', 'http://localhost:5000')

try:
    import stripe
    stripe.api_key = STRIPE_SECRET_KEY
    STRIPE_AVAILABLE = bool(STRIPE_SECRET_KEY)
except ImportError:
    STRIPE_AVAILABLE = False

DATA_FILE = os.path.join(os.path.dirname(__file__), 'data', 'recipes.json')
os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'w') as f:
        json.dump([], f)

CATEGORIES = [
    "Beef", "Chicken", "Pork", "Fish", "Seafood", "Pasta",
    "Vegetarian", "Vegan", "Soup", "Salad", "Dessert",
    "Breakfast", "Side", "Other"
]

def load_recipes():
    try:
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    except:
        return []

def save_recipes(recipes):
    with open(DATA_FILE, 'w') as f:
        json.dump(recipes, f, indent=2)

@app.route('/')
def landing():
    return render_template('landing.html', stripe_available=STRIPE_AVAILABLE)

@app.route('/app')
def app_view():
    return render_template('index.html', categories=CATEGORIES, stripe_available=STRIPE_AVAILABLE)

@app.route('/pricing')
def pricing():
    return render_template('pricing.html', stripe_available=STRIPE_AVAILABLE, domain=DOMAIN)

@app.route('/api/scrape', methods=['POST'])
def scrape_recipe():
    data = request.json
    url = data.get('url', '').strip()
    if not url:
        return jsonify({'error': 'No URL provided'}), 400
    try:
        scraper = scrape_me(url, wild_mode=True)
        recipe = {
            'id': str(uuid.uuid4()),
            'title': scraper.title() or 'Untitled Recipe',
            'ingredients': scraper.ingredients() or [],
            'instructions': scraper.instructions_list() or ([scraper.instructions()] if scraper.instructions() else []),
            'servings': scraper.yields() or '',
            'time': scraper.total_time() or '',
            'image': scraper.image() or '',
            'source': url,
            'category': data.get('category', 'Other'),
            'rating': 0,
            'cost': data.get('cost', 0),
            'notes': '',
            'created': datetime.utcnow().isoformat()
        }
        return jsonify(recipe)
    except Exception as e:
        return jsonify({'error': f'Could not scrape recipe: {str(e)}'}), 400

@app.route('/api/recipes', methods=['GET'])
def get_recipes():
    return jsonify(load_recipes())

@app.route('/api/recipes', methods=['POST'])
def save_recipe():
    recipe = request.json
    if not recipe.get('id'):
        recipe['id'] = str(uuid.uuid4())
    recipe['created'] = recipe.get('created') or datetime.utcnow().isoformat()
    recipes = load_recipes()
    existing = next((i for i, r in enumerate(recipes) if r.get('id') == recipe['id']), None)
    if existing is not None:
        recipes[existing] = recipe
    else:
        recipes.insert(0, recipe)
    save_recipes(recipes)
    return jsonify(recipe)

@app.route('/api/create-checkout-session', methods=['POST'])
def create_checkout_session():
    if not STRIPE_AVAILABLE:
        return jsonify({'error': 'Stripe not configured. Add STRIPE_SECRET_KEY and STRIPE_PRICE_ID to .env'}), 400
    try:
        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price': STRIPE_PRICE_ID,
                'quantity': 1,
            }],
            mode='payment',
            success_url=DOMAIN + '/success?session_id={CHECKOUT_SESSION_ID}',
            cancel_url=DOMAIN + '/pricing',
        )
        return jsonify({'id': session.id})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/success')
def success():
    session_id = request.args.get('session_id')
    # In production, verify the session with Stripe here
    return render_template('success.html', session_id=session_id)

@app.route('/api/categories')
def get_categories():
    return jsonify(CATEGORIES)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
