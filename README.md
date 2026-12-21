# Md. Mehedi Hasan: Portfolio (Django)

## Edit content
Everything (companies, roles, projects, skills, links) is in `portfolio/data.py`.
Empty values are hidden. Set `"show": False` on any project you cannot share publicly.

## Add files
- CV: put your PDF at `static/cv/Mehedi_Hasan_CV.pdf`
- Photo: put an image in `static/img/` and set `"photo": "img/yourfile.jpg"` in `PROFILE`
- Project screenshots: `static/img/projects/` and set `"image": "img/projects/x.png"`
- Company logos: set `"logo": "img/logos/x.png"` in `TIMELINE`

## Run locally
    python -m venv venv && source venv/bin/activate
    pip install -r requirements.txt
    DEBUG=1 python manage.py runserver

## Deploy on Vercel
1. Push this folder to GitHub.
2. Vercel > Add New Project > import the repo (framework preset: Other).
3. Add environment variable `SECRET_KEY` (any long random string).
4. Deploy. For a custom domain, also set `EXTRA_HOSTS=yourdomain.com` and `EXTRA_ORIGINS=https://yourdomain.com`.

## Contact form email (optional)
Set `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` and `CONTACT_TO` in Vercel.
Without them, the form opens the visitor's email app addressed to `PROFILE["email"]`.
