import utils


def cdm(metadata):
    url = metadata["identifier"][-1]
    thumbnail = utils.generate_cdm_thumbnail(metadata["identifier"][-1])
    iiif_manifest = utils.generate_cdm_iiif_manifest(metadata["identifier"][-1])
    return url, thumbnail, iiif_manifest


def frb(metadata):
    url = utils.format_metadata("location.url", metadata, "string").replace("/oai/", "/")
    thumbnail = utils.format_metadata("location.url_preview", metadata, "string")
    return url, thumbnail, ""


def kcpl1(metadata):
    url = metadata["identifier"][1]
    thumbnail = metadata["identifier"][2]
    return url, thumbnail, ""


def kcpl2(metadata):
    url = metadata["publisher"][0]
    thumbnail = ""
    return url, thumbnail, ""


#def um(metadata):
#    url = f"https://dl.mospace.umsystem.edu/{metadata['institution_id']}/islandora/object/{metadata['identifier'][0]}"
#    thumbnail = metadata["identifier.thumbnail"][0] if "identifier.thumbnail" in metadata else ""
#    return url, thumbnail, ""


def wustl1(metadata):
    url = metadata["identifier"][0] if "identifier" in metadata else ""
    thumbnail = metadata["identifier"][1] if "identifier" in metadata else ""
    return url, thumbnail, ""


def wustl2(metadata):
    url = [i for i in metadata["identifier"] if "omeka.wustl.edu/omeka/items" in i][0]
    thumbnail = [t for t in metadata["identifier"] if "omeka.wustl.edu/omeka/files/" in t][0] if len(
        [t for t in metadata["identifier"] if "omeka.wustl.edu/omeka/files/" in t]) > 0 else ""
    return url, thumbnail, ""


def lhl(metadata):
    url = "https://catalog.lindahall.org/permalink/01LINDAHALL_INST/19lda7s/alma" + \
          metadata['header']["identifier"][0].split(":")[-1]
    thumbnail = "https://catalog.lindahall.org/view/delivery/thumbnail/01LINDAHALL_INST/" + \
                metadata['header']["identifier"][0].split(":")[-1]
    return url, thumbnail, ""


def grinnell(metadata): 
    url = "https://grinnell.primo.exlibrisgroup.com/permalink/01GCL_INST/1g018f9/alma" + \
          metadata['header']["identifier"][0].split(":")[-1]
    thumbnail = "https://grinnell.primo.exlibrisgroup.com/view/delivery/thumbnail/01GCL_INST/" + \
                metadata['header']["identifier"][0].split(":")[-1]
    return url, thumbnail, ""


def uni(metadata):
    url = metadata["identifier"][0]
    thumbnail = ""
    if 'description' in metadata:
        for d in metadata['description']:
            if d.split('.')[-1] in ['jpg', 'jpeg'] and d[:4] == 'http':
                thumbnail = d
                break
    return url, thumbnail, ""


def isu(metadata):
    verbose_url = ""
    short_url = ""
    for identifier in metadata['identifier']:
        if identifier.split(':')[0] == 'isu':
            verbose_url = f"https://digitalcollections.lib.iastate.edu/islandora/object/{identifier}"
        elif 'https://n2t.net' in identifier:
            short_url = identifier
    url = verbose_url if verbose_url else short_url

    thumbnail = metadata["identifier.thumbnail"]

    return url, thumbnail, ""

def slcl(metadata): 
    url = metadata["identifier"][0]
    thumbnail = "https://slcl.recollectcms.com/assets/nodeimg/" + url.split("/")[-1] + "/150/square:1/"
    return url, thumbnail, ""

def ku(metadata):
    for identifier in metadata['identifier']:
        if identifier[0:27] == 'https://digital.lib.ku.edu/':
            url = identifier
            break
    thumbnail = metadata["identifier.thumbnail"][0] if "identifier.thumbnail" in metadata else ""
    return url, thumbnail, ""

def uiowa(metadata):
    for identifier in metadata['identifier']:
        if identifier[0:29] == 'https://digital.lib.uiowa.edu':
            url = identifier
            break
    thumbnail = metadata["identifier.thumbnail"][0] if "identifier.thumbnail" in metadata else ""
    return url, thumbnail, ""

def mizzou(metadata):
    for identifier in metadata['identifier']:
        if identifier[0:36] == 'https://digital.library.missouri.edu':
            url = identifier
            break
    thumbnail = metadata["identifier.thumbnail"][0] if "identifier.thumbnail" in metadata else ""
    return url, thumbnail, ""

def umkc(metadata):
    for identifier in metadata['identifier']:
        if identifier[0:32] == 'https://digital.library.umkc.edu':
            url = identifier
            break
    thumbnail = metadata["identifier.thumbnail"][0] if "identifier.thumbnail" in metadata else ""
    return url, thumbnail, ""

def umsl(metadata):
    for identifier in metadata['identifier']:
        if identifier[0:32] == 'https://digital.library.umsl.edu':
            url = identifier
            break
    thumbnail = metadata["identifier.thumbnail"][0] if "identifier.thumbnail" in metadata else ""
    return url, thumbnail, ""

def isu(metadata):
    url = ''
    thumbnail = ''
    for identifier in metadata['identifier']:
        if identifier[0:21] == 'https://n2t.net/ark:/':
            url = identifier
            break
        if r'\/thumbs\/' in identifier:
            thumbnail = identifier
    return url, thumbnail, ""
