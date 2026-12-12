# Run ONCE with internet, from the folder that holds traffixai_platform.html:  python get_offline.py
import urllib.request, json, os
def get(url, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    urllib.request.urlretrieve(url, path); print('ok  ', path)
try:
    get('https://cdn.jsdelivr.net/npm/@tensorflow/tfjs@4.17.0/dist/tf.min.js', 'libs/tf.min.js')
    get('https://cdn.jsdelivr.net/npm/@tensorflow-models/coco-ssd@2.2.3/dist/coco-ssd.min.js', 'libs/coco-ssd.min.js')
    base = 'https://storage.googleapis.com/tfjs-models/savedmodel/mobilenet_v2/'
    get(base + 'model.json', 'models/mobilenet_v2/model.json')
    for grp in json.load(open('models/mobilenet_v2/model.json'))['weightsManifest']:
        for p in grp['paths']: get(base + p, 'models/mobilenet_v2/' + p)
    print('\nDone. Now run: python -m http.server 8000  and open http://localhost:8000/traffixai_platform.html')
except Exception as e:
    print('FAILED:', e, '\nThe page still works online; the offline copy is incomplete.')
