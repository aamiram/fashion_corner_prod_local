# Fashion Studio Website

A simple Fashion Studio website built with HTML, CSS, JavaScript, and Python Flask.
This project includes:

- Homepage with cosmetics, jewelry, ladies electronics, and ladies purses sections
- Subcategory browsing for lipstick, eyeliner, powder, earrings, necklaces, bracelets, rings, hair styling tools, epilators, facial care devices, clutches, totes, and more
- Basket page for reviewing selected items and placing orders
- Shop Info page with details about the store
- Owner upload GUI for product images
- Admin dashboard to review uploaded images and orders
- Architecture page describing AWS EC2 + S3 deployment

## Run locally

1. Install Python dependencies:

   python -m pip install -r requirements.txt

2. Start the Flask app:

   python app.py

3. Open `http://127.0.0.1:5000` in your browser.

## AWS Deployment Idea

- Host the Flask application on an AWS EC2 instance.
- Store product and upload images in Amazon S3.
- Use S3 for static image hosting and EC2 for the dynamic website.

## Notes

- Uploaded images are saved to `static/uploads` locally for development.
- The `admin` page is designed for the owner to review orders and uploads.
#adding the line for comment in git