import instaloader

CONT_SESIUNE = 'cezardumitrescu_'
CONT_URMARIT = 'ddamian.grs'

def colecteaza():
    L = instaloader.Instaloader()
    L.load_session_from_file(CONT_SESIUNE)

    if L.test_login() is None:
        raise RuntimeError("Nu s-a putut loga.")
    profil = instaloader.Profile.from_username(L.context, CONT_URMARIT)

    urmaritori = dict()
    for urmaritor in profil.get_followers():
        urmaritori[str(urmaritor.userid)] = urmaritor.username

    if len(urmaritori) < 0.95 * profil.followers:
        raise RuntimeError("Nu a luat numarul corect de urmaritori.")

    return urmaritori   