# Django Personal Portfolio

A responsive, admin-managed personal portfolio built with Django, SQLite3, HTML, CSS and Bootstrap 5. The design takes inspiration from the SmartEDU template's full-width hero, clean section layout, timeline, cards and responsive navigation. It is an original implementation and does not bundle ThemeWagon's proprietary/demo assets.

## Features
- Single website profile with profile photo, hero image, resume, contact details and headline
- Work experience, education, skills and services
- Projects with cover image and multiple gallery images
- Certifications and testimonials
- Social links
- Contact form saved to Django Admin
- Responsive Bootstrap 5 layout
- SQLite database and local media uploads

## 1. Requirements
- Windows 10/11, macOS or Linux
- Python 3.10+ (Python 3.12 recommended)
- Internet connection for Bootstrap CDN assets

## 2. Run on Windows
Open Command Prompt in the extracted `django_personal_portfolio` folder.

```bat
py -3.12 -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py makemigrations portfolio
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open:
- Website: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

If `py -3.12` is not available, use `python -m venv venv`.

## 3. First-time content setup
1. Sign in at `/admin/` using the superuser credentials.
2. Open **Website profile** and add your name, designation, tagline, biography, email, phone, location, profile picture and resume.
3. Add Social links, Skills, Education, Experiences and Services.
4. Add Projects. Upload a cover image and add gallery images in the inline section at the bottom of the project edit page.
5. Add Certifications and Testimonials.
6. Open the website in another tab and refresh.

All portfolio content is controlled from Admin. The contact form is public; submitted messages appear under **Contact messages** in Admin. Do not share your admin URL credentials.

## 4. Media and database backup
- SQLite database: `db.sqlite3`
- Uploaded pictures/files: `media/`
- Back up BOTH before moving or deploying the site.
- To back up on Windows, stop the server and copy `db.sqlite3` and the entire `media` folder to a safe location.
- Do not commit a real production database, uploaded private files, or secret keys to a public Git repository.

## 5. Free hosting: PythonAnywhere (SQLite-friendly beginner route)
Important: free-plan policies and quotas change. PythonAnywhere's current free-account help page lists a small disk quota, limited CPU, one web app and a one-month web-app expiry for new free accounts. Check the current terms before relying on it for a long-term public site. SQLite is supported because the app and database live on the account filesystem. Keep local backups of `db.sqlite3` and `media/`.

### A. Prepare the project
1. Create an account at https://www.pythonanywhere.com/
2. Create a GitHub account at https://github.com/ (optional but easiest for uploading code).
3. Create a new GitHub repository and upload the project files. Do not upload `db.sqlite3`, `media/`, `venv/`, or secrets.
4. In PythonAnywhere open **Consoles → Bash**.

### B. Clone and install
Replace `YOUR-GITHUB-USERNAME` and `YOUR-REPOSITORY` with your own values.

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

If Python 3.12 is not offered on your account, choose an available supported Python version in the PythonAnywhere dashboard and create the virtual environment with that version.

### C. Create the web app
1. Open **Web → Add a new web app**.
2. Choose **Manual configuration**, then select the same Python version used for the virtual environment.
3. In the Virtualenv field enter the full path, for example `/home/YOUR-USERNAME/YOUR-REPOSITORY/.venv`.
4. In the Code section set the source code and working directory to `/home/YOUR-USERNAME/YOUR-REPOSITORY`.
5. Open the WSGI configuration file and replace its contents with:

```python
import os
import sys

project_home = '/home/YOUR-USERNAME/YOUR-REPOSITORY'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

os.environ['DJANGO_SECRET_KEY'] = 'replace-with-a-long-random-secret'
os.environ['DJANGO_DEBUG'] = 'False'
os.environ['DJANGO_ALLOWED_HOSTS'] = 'YOUR-USERNAME.pythonanywhere.com'

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_project.settings')
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

Use a long random secret and keep it private. Replace every placeholder.

### D. Configure static and media files
In the **Web** tab, add these mappings (replace paths):
- URL `/static/` → Directory `/home/YOUR-USERNAME/YOUR-REPOSITORY/staticfiles`
- URL `/media/` → Directory `/home/YOUR-USERNAME/YOUR-REPOSITORY/media`

Then go to the Bash console:

```bash
cd ~/YOUR-REPOSITORY
source .venv/bin/activate
python manage.py collectstatic --noinput
python manage.py migrate
```

Open the **Web** tab and click **Reload**. Visit `https://YOUR-USERNAME.pythonanywhere.com/` and sign in at `/admin/`.

### E. Uploading new pictures after deployment
Use the Django Admin upload fields as usual. They save to `media/`. Keep the `media` directory inside your account's persistent home filesystem. Download periodic copies of the media folder and `db.sqlite3` as backups.

### F. Updating the deployed code
After pushing changes to GitHub, in the PythonAnywhere Bash console:

```bash
cd ~/YOUR-REPOSITORY
git pull
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
```

Then click **Reload** in the Web tab.

## 6. Render note
Render offers a free Django web service, but its free filesystem is ephemeral: SQLite files and uploaded media can be lost on restart, spin-down or redeploy. Therefore, this project is not configured to use Render as a durable SQLite host. If you later choose Render, move to a persistent database and media-storage service or use a paid persistent disk. See https://render.com/docs/free.

## 7. Production security checklist
- `DEBUG=False`
- Set a unique secret key using environment variables
- Set `ALLOWED_HOSTS` to your real host name
- Use HTTPS
- Keep admin credentials private and strong
- Back up SQLite and media regularly
- Run `python manage.py check --deploy` before a production launch
- Never use Django's development server as a production server

## 8. Troubleshooting
**No images appear:** confirm the `/media/` mapping and that files exist under the `media/` folder.

**CSS missing:** run `python manage.py collectstatic --noinput`; confirm `/static/` mapping.

**DisallowedHost:** add your exact hostname to `DJANGO_ALLOWED_HOSTS` (comma-separated).

**No admin login:** run `python manage.py createsuperuser` in the activated virtual environment.

**Image upload error:** confirm Pillow installed and use JPG, PNG or WEBP images of reasonable size.

## Reference
Visual direction: https://themewagon.com/themes/free-html5-education-website-template-smartedu/
The page uses an education-template-inspired layout, but the code and styling in this project are independently written for a personal portfolio.
