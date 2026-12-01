@app.route('/api/scrape', methods=['POST'])
def scrape_recipe():
data = request.json
url = data.get('url', '').strip()
if not url:
return jsonify({'error': 'No URL provided'}), 400
try:
# Works with both old and new recipe-scrapers versions
try:
scraper = scrape_me(url, wild_mode=True)
except TypeError:
scraper = scrape_me(url)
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
    app.run(host='0.0.0.0', port=5000, debug=True)
