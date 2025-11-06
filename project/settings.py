from pathlib import Path
import os
# L'import de 'STATIC_ROOT' depuis global_settings a été supprimé (il n'était pas utilisé)

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-txp*2r1g5v6&y+miv4xutk_=g_r0rs!$wzu2^092z$6+8tl@7#'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = ['localhost', '127.0.0.1', 'undeformable-cynthia-unputatively.ngrok-free.dev']

# Application definition

INSTALLED_APPS = [
    # my App
    'app',
    'analytical',
    'rest_framework',
    
    # default apps
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

# <-- CORRIGÉ : Les deux points (:) et l'espace ont été supprimés
GOOGLE_ANALYTICS_ID = 'G-GNN09K7E55'


MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        
        # <-- MODIFIÉ : Utilisation de pathlib (Path) pour la cohérence
        'DIRS': [BASE_DIR / 'templates'],

        # This is important for finding templates inside your apps
        'APP_DIRS': True,

       'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# Assuming your project is named 'project', this should be the correct value
WSGI_APPLICATION = 'project.wsgi.application'


# Database
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Password validation
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = 'static/'

# Dossier où 'collectstatic' copiera les fichiers pour la production
STATIC_ROOT = 'staticfiles'

# Dossiers où Django cherche les fichiers statiques en développement
STATICFILES_DIRS = [
    BASE_DIR / 'static',  # ou 'assets' si vous l'avez nommé ainsi
]

# Default primary key field type
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Google Analytics Settings


# (on garde la version Pathlib définie en haut du fichier)
# Chemin vers le fichier JSON du compte de service GA4
GA4_CREDENTIALS_PATH = BASE_DIR / "vibration-1741343220400-3d77d1344748.json"

# ID de propriété GA4
GA4_PROPERTY_ID = "510979348"

# Définir la variable d’environnement pour Google API (optionnel mais utile)
# (L'import 'os' du haut du fichier est utilisé ici)
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = str(GA4_CREDENTIALS_PATH)

# RadioPlayer Settings

RADI_PLAYER_API_KEY = os.getenv("RADI_PLAYER_API_KEY")
RADI_PLAYER_PRIVATE_KEY_PATH = os.getenv("RADI_PLAYER_PRIVATE_KEY_PATH")
