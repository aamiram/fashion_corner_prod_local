from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.utils import secure_filename
import os
from functools import wraps

UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'static', 'uploads')
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

app = Flask(__name__)
app.secret_key = 'fashionstudio-secret-key'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Admin credentials
ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = '1parveen0'

orders = []

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('admin_logged_in'):
            flash('Please login first.')
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function
products = {

    'cosmetics': {
        'Eyeliner': [
            {'name': 'Black Eyeliner Pencil', 'price': '$15', 'description': 'Precision black eyeliner for bold looks.', 'image': 'https://images.unsplash.com/photo-1508669232496-51c8c95d45d6?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Brown Liquid Liner', 'price': '$18', 'description': 'Smooth liquid liner for defined eyes.', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'}
        ],
        'Lipstick & Lip Liner': [
            {'name': 'Silk Lipstick Rose', 'price': '$25', 'description': 'Creamy finish for a confident look.', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Matte Lipstick Pink', 'price': '$22', 'description': 'Velvet color with long-lasting comfort.', 'image': 'https://images.unsplash.com/photo-1543163521-1bf6b62d1f11?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Lip Liner Nude', 'price': '$14', 'description': 'Define lips with precision liner.', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'}
        ],
        'Mascara & Eyebrushes': [
            {'name': 'Volumizing Mascara', 'price': '$20', 'description': 'Build volume and length effortlessly.', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Eye Brush Set', 'price': '$24', 'description': 'Professional brushes for perfect eyeshadow.', 'image': 'https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?auto=format&fit=crop&w=800&q=80'}
        ],
        'Highlighter Blush Makeup Brush': [
            {'name': 'Rose Gold Highlighter', 'price': '$28', 'description': 'Subtle glow for luminous skin.', 'image': 'https://images.unsplash.com/photo-1494526585095-c41746248156?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Peach Blush', 'price': '$22', 'description': 'Natural flush for rosy cheeks.', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Makeup Brush Collection', 'price': '$32', 'description': 'Complete set for flawless application.', 'image': 'https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?auto=format&fit=crop&w=800&q=80'}
        ],
        'Lenses': [
            {'name': 'Brown Contact Lenses', 'price': '$35', 'description': 'Comfortable colored lenses for daily wear.', 'image': 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Gray Contact Lenses', 'price': '$35', 'description': 'Enhance your eyes with gray tones.', 'image': 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=800&q=80'}
        ],
        'Foundation': [
            {'name': 'Liquid Foundation Fair', 'price': '$30', 'description': 'Smooth coverage for a flawless base.', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Liquid Foundation Medium', 'price': '$30', 'description': 'Full coverage foundation for all skin types.', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Powder Foundation', 'price': '$26', 'description': 'Lightweight powder for natural finish.', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'}
        ],
        'Face Powder': [
            {'name': 'Setting Powder Translucent', 'price': '$28', 'description': 'Lock makeup for all-day wear.', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Loose Powder Glow', 'price': '$25', 'description': 'Shimmering powder for radiant finish.', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'}
        ]
    },
    'jewelry': {
        'Bracelets': [
            {'name': 'Rose Gold Bracelet', 'price': '$65', 'description': 'Lightweight shimmer with soft curves.', 'image': 'https://images.unsplash.com/photo-1541099649105-f69ad21f3246?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Silver Chain Bracelet', 'price': '$55', 'description': 'Classic elegance for everyday wear.', 'image': 'https://images.unsplash.com/photo-1541099649105-f69ad21f3246?auto=format&fit=crop&w=800&q=80'}
        ],
        'Bangles': [
            {'name': 'Gold Bangle Set', 'price': '$48', 'description': 'Traditional style with modern finish.', 'image': 'https://images.unsplash.com/photo-1541099649105-f69ad21f3246?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Marble Bangles', 'price': '$52', 'description': 'Elegant bangles with stone inlay.', 'image': 'https://images.unsplash.com/photo-1541099649105-f69ad21f3246?auto=format&fit=crop&w=800&q=80'}
        ],
        'Watches': [
            {'name': 'Rose Gold Watch', 'price': '$85', 'description': 'Stylish timepiece with feminine design.', 'image': 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Silver Analog Watch', 'price': '$75', 'description': 'Classic watch for elegant occasions.', 'image': 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=800&q=80'}
        ],
        'Earrings': [
            {'name': 'Pearl Drop Earrings', 'price': '$60', 'description': 'Soft luminous pearls for every occasion.', 'image': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Diamond Stud Earrings', 'price': '$70', 'description': 'Sparkling studs for timeless beauty.', 'image': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=800&q=80'}
        ],
        'Necklaces': [
            {'name': 'Delicate Heart Necklace', 'price': '$82', 'description': 'A gentle centerpiece for romantic style.', 'image': 'https://images.unsplash.com/photo-1522312346375-d1a52e2b99b3?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Gold Pendant Necklace', 'price': '$78', 'description': 'Elegant pendant with chain.', 'image': 'https://images.unsplash.com/photo-1522312346375-d1a52e2b99b3?auto=format&fit=crop&w=800&q=80'}
        ],
        'Bindi': [
            {'name': 'Traditional Gold Bindi', 'price': '$12', 'description': 'Classic bindi for special occasions.', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Decorative Bindi Set', 'price': '$18', 'description': 'Variety pack of beautiful bindis.', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'}
        ],
        'Finger Rings': [
            {'name': 'Lace Band Ring', 'price': '$55', 'description': 'Elegant imitation stone with feminine warmth.', 'image': 'https://images.unsplash.com/photo-1545239351-1141bd82e8a6?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Gold Wrap Ring', 'price': '$48', 'description': 'Adjustable wrap style ring.', 'image': 'https://images.unsplash.com/photo-1545239351-1141bd82e8a6?auto=format&fit=crop&w=800&q=80'}
        ]
    },
    'electronics': {
        'Hair Styling': [
            {
                'name': 'Hair Straightener',
                'price': '$55',
                'description': 'Sleek ceramic plates for polished locks.',
                'image': 'https://images.unsplash.com/photo-1512907700022-31f58a0f7a30?auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Hair Dryer',
                'price': '$48',
                'description': 'Fast drying with soft styling airflow.',
                'image': 'https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Hair Curler',
                'price': '$42',
                'description': 'Create waves and curls with smooth heat.',
                'image': 'https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Hair Crimper',
                'price': '$40',
                'description': 'Add volume and texture with gentle crimping.',
                'image': 'https://images.unsplash.com/photo-1512907700022-31f58a0f7a30?auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Hot Air Brush',
                'price': '$50',
                'description': 'Dry and style in one easy step.',
                'image': 'https://images.unsplash.com/photo-1494526585095-c41746248156?auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Hair Volumizer',
                'price': '$52',
                'description': 'Boost volume for fuller, softer hair.',
                'image': 'https://images.unsplash.com/photo-1494526585095-c41746248156?auto=format&fit=crop&w=800&q=80'
            }
        ],
        'Grooming': [
            {
                'name': 'Epilator',
                'price': '$35',
                'description': 'Precise hair removal for silky smooth skin.',
                'image': 'https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Electric Shaver',
                'price': '$30',
                'description': 'Gentle shaving with close, skin-friendly comfort.',
                'image': 'https://images.unsplash.com/photo-1545239351-1141bd82e8a6?auto=format&fit=crop&w=800&q=80'
            }
        ],
        'Facial Care': [
            {
                'name': 'Facial Hair Remover',
                'price': '$28',
                'description': 'Removes fine hair with a delicate touch.',
                'image': 'https://images.unsplash.com/photo-1519710164239-da123dc03ef4?auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Facial Steamer',
                'price': '$45',
                'description': 'Steam care for glowing, refreshed skin.',
                'image': 'https://images.unsplash.com/photo-1494526585095-c41746248156?auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Facial Cleansing Brush',
                'price': '$32',
                'description': 'Deep cleanse with soft rotating bristles.',
                'image': 'https://images.unsplash.com/photo-1512907700022-31f58a0f7a30?auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'Blackhead Remover Vacuum',
                'price': '$48',
                'description': 'Gentle suction for clearer pores.',
                'image': 'https://images.unsplash.com/photo-1519710164239-da123dc03ef4?auto=format&fit=crop&w=800&q=80'
            },
            {
                'name': 'LED Face Mask',
                'price': '$65',
                'description': 'Light therapy for skin renewal and glow.',
                'image': 'https://images.unsplash.com/photo-1508669232496-51c8c95d45d6?auto=format&fit=crop&w=800&q=80'
            }
        ]
    },
    'purses': {
        'Tote Bags': [
            {'name': 'Everyday Tote', 'price': '$65', 'description': 'Spacious tote with soft style.', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Lavender Tote', 'price': '$68', 'description': 'Pastel colored tote for daily use.', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'}
        ],
        'Wallets with Holder': [
            {'name': 'Rose Gold Wallet', 'price': '$42', 'description': 'Compact wallet with card holders.', 'image': 'https://images.unsplash.com/photo-1520962918568-713860ff57b8?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Multi-Slot Wallet', 'price': '$48', 'description': 'Organized storage with multiple compartments.', 'image': 'https://images.unsplash.com/photo-1520962918568-713860ff57b8?auto=format&fit=crop&w=800&q=80'}
        ],
        'School Bags': [
            {'name': 'Backpack Pink', 'price': '$55', 'description': 'Durable backpack for students.', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'},
            {'name': 'College Backpack', 'price': '$62', 'description': 'Spacious compartments for books and laptops.', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'}
        ],
        'Mini Purses': [
            {'name': 'Sparkle Mini Bag', 'price': '$38', 'description': 'Tiny companion for polished looks.', 'image': 'https://images.unsplash.com/photo-1529626455594-4ff0802cfb7e?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Crossbody Mini Bag', 'price': '$42', 'description': 'Small bag with long strap.', 'image': 'https://images.unsplash.com/photo-1529626455594-4ff0802cfb7e?auto=format&fit=crop&w=800&q=80'}
        ],
        'Party Wear Clutch': [
            {'name': 'Blush Clutch', 'price': '$52', 'description': 'Sleek evening clutch with feminine charm.', 'image': 'https://images.unsplash.com/photo-1520962918568-713860ff57b8?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Gold Evening Clutch', 'price': '$58', 'description': 'Elegant clutch for special events.', 'image': 'https://images.unsplash.com/photo-1520962918568-713860ff57b8?auto=format&fit=crop&w=800&q=80'}
        ],
        'Lunch Bags': [
            {'name': 'Thermal Lunch Bag', 'price': '$32', 'description': 'Keep food fresh with insulated design.', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'},
            {'name': 'Pink Lunch Tote', 'price': '$38', 'description': 'Stylish lunch carrier for work or school.', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'}
        ]
    }
}

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def get_products(section, subcategory=None):
    if section not in products:
        return []
    if subcategory:
        return products[section].get(subcategory, [])
    return [item for group in products[section].values() for item in group]


def get_subcategories(section):
    return list(products.get(section, {}).keys())


def get_cart():
    return session.setdefault('cart', [])


@app.route('/')
def index():
    featured = [
        {'name': 'Lipstick & Lip Liner', 'price': '$25', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'},
        {'name': 'Pearl Drop Earrings', 'price': '$60', 'image': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=800&q=80'},
        {'name': 'Hair Straightener', 'price': '$55', 'image': 'https://images.unsplash.com/photo-1512907700022-31f58a0f7a30?auto=format&fit=crop&w=800&q=80'},
        {'name': 'Tote Bags', 'price': '$65', 'image': 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'}
    ]
    subtitle = 'A feminine space for cosmetics, jewelry, ladies electronics, and ladies purses.'
    return render_template('index.html', featured=featured, subtitle=subtitle)


@app.route('/cosmetics')
def cosmetics():
    selected = request.args.get('subcategory', 'Lipstick & Lip Liner')
    categories = get_subcategories('cosmetics')
    items = get_products('cosmetics', selected)
    return render_template('cosmetics.html', items=items, categories=categories, section='cosmetics', current=selected)


@app.route('/jewelry')
def jewelry():
    selected = request.args.get('subcategory', 'Bracelets')
    categories = get_subcategories('jewelry')
    items = get_products('jewelry', selected)
    return render_template('jewelry.html', items=items, categories=categories, section='jewelry', current=selected)


@app.route('/electronics')
def electronics():
    selected = request.args.get('subcategory', 'Hair Styling')
    categories = get_subcategories('electronics')
    items = get_products('electronics', selected)
    return render_template('electronics.html', items=items, categories=categories, section='electronics', current=selected)


@app.route('/purses')
def purses():
    selected = request.args.get('subcategory', 'Tote Bags')
    categories = get_subcategories('purses')
    items = get_products('purses', selected)
    return render_template('purses.html', items=items, categories=categories, section='purses', current=selected)


@app.route('/add-to-cart', methods=['POST'])
def add_to_cart():
    name = request.form.get('name')
    price = request.form.get('price')
    image = request.form.get('image')
    category = request.form.get('category')

    if not name or not price or not category:
        flash('Unable to add this item to the basket.')
        return redirect(request.referrer or url_for('index'))

    cart = get_cart()
    cart.append({
        'name': name,
        'price': price,
        'image': image,
        'category': category
    })
    session['cart'] = cart
    flash('Item added to your basket.')
    return redirect(request.referrer or url_for('index'))


@app.route('/remove-from-cart/<int:index>')
def remove_from_cart(index):
    cart = get_cart()
    if 0 <= index < len(cart):
        cart.pop(index)
        session['cart'] = cart
        flash('Item removed from the basket.')
    return redirect(url_for('basket'))


@app.route('/basket', methods=['GET', 'POST'])
def basket():
    cart = get_cart()
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')

        if not cart:
            flash('Your basket is empty.')
            return redirect(url_for('basket'))

        if not name or not email:
            flash('Please enter your name and email to place the order.')
            return redirect(url_for('basket'))

        orders.append({
            'name': name,
            'email': email,
            'items': cart.copy(),
            'status': 'Pending'
        })
        session['cart'] = []
        flash('Order placed successfully. Thank you for shopping with Fashion Studio.')
        return redirect(url_for('basket'))

    return render_template('basket.html', cart=cart)


@app.route('/shop-info')
def shop_info():
    return render_template('shop_info.html')


@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        category = request.form.get('category')
        title = request.form.get('title')
        price = request.form.get('price')
        file = request.files.get('image')

        if not title or not price or not file or not category:
            flash('Please provide all fields and select an image.')
            return redirect(url_for('upload'))

        if not allowed_file(file.filename):
            flash('Only PNG, JPG, JPEG and GIF files are allowed.')
            return redirect(url_for('upload'))

        filename = secure_filename(file.filename)
        saved_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(saved_path)

        new_item = {'name': title, 'price': price, 'description': '', 'image': filename}
        if category in products:
            if isinstance(products[category], dict):
                default_sub = next(iter(products[category]))
                products[category][default_sub].append(new_item)
                flash('Image uploaded successfully and product added to the default subcategory.')
            else:
                products[category].append(new_item)
                flash('Image uploaded successfully and product added to the section.')
        else:
            flash('Invalid category selected.')
        return redirect(url_for('upload'))

    return render_template('upload.html')


@app.route('/admin-login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session['admin_logged_in'] = True
            flash('Login successful!')
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid username or password.')
    
    return render_template('admin_login.html')


@app.route('/admin-logout')
def admin_logout():
    session['admin_logged_in'] = False
    flash('Logged out successfully.')
    return redirect(url_for('index'))


@app.route('/admin-dashboard')
@login_required
def admin_dashboard():
    return render_template('admin_dashboard.html', categories=products, sections=['cosmetics', 'jewelry', 'electronics', 'purses'])


@app.route('/admin-add-product', methods=['GET', 'POST'])
@login_required
def admin_add_product():
    sections = list(products.keys())
    subcategories = {}
    for section in sections:
        subcategories[section] = list(products[section].keys())
    
    if request.method == 'POST':
        section = request.form.get('section')
        subcategory = request.form.get('subcategory')
        product_name = request.form.get('product_name')
        product_price = request.form.get('product_price')
        product_description = request.form.get('product_description', '')
        file = request.files.get('image')
        
        if not section or not subcategory or not product_name or not product_price:
            flash('Please fill all required fields.')
            return redirect(url_for('admin_add_product'))
        
        if file and file.filename != '':
            if not allowed_file(file.filename):
                flash('Only PNG, JPG, JPEG and GIF files are allowed.')
                return redirect(url_for('admin_add_product'))
            
            filename = secure_filename(file.filename)
            saved_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(saved_path)
            image_url = f"/static/uploads/{filename}"
        else:
            image_url = 'https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=800&q=80'
        
        # Add product to the selected section and subcategory
        if section in products and subcategory in products[section]:
            new_product = {
                'name': product_name,
                'price': f"${product_price}",
                'description': product_description,
                'image': image_url
            }
            products[section][subcategory].append(new_product)
            flash(f'Product "{product_name}" added successfully to {section} > {subcategory}!')
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid section or subcategory.')
            return redirect(url_for('admin_add_product'))
    
    return render_template('admin_add_product.html', sections=sections, subcategories=subcategories)


@app.route('/api/subcategories/<section>')
def get_section_subcategories(section):
    if section in products:
        return {'subcategories': list(products[section].keys())}
    return {'subcategories': []}


@app.route('/admin')
@login_required
def admin():
    upload_files = os.listdir(app.config['UPLOAD_FOLDER'])
    return render_template('admin.html', orders=orders, uploads=upload_files)


@app.route('/architecture')
def architecture():
    return render_template('architecture.html')


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
