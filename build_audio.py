import os, json, base64, urllib.request, sys
KEY=os.environ["GOOGLE_TTS_API_KEY"]; VOICE=sys.argv[1] if len(sys.argv)>1 else "en-US-Neural2-F"
W="cap ram fin pet hit bat log jet tub bug dip pot lap dam pin hop lip net wig ten vet hat fix mud tap kid map cut top rub mane cube hive cone bake time wide cane mule dome tune vase mute five dune bite fuse cave have hike tube game cute nose gate name wipe lake vote rope the has out this up my in and open desk under book down help wash glue hello close spoon water chair paper class spray angry behind bottle friend sticker crayon".split()
assert len(W)==90
IPA={"the":"ðə","has":"hæz","up":"ʌp","my":"maɪ","in":"ɪn","and":"ænd","glue":"ɡluː","close":"kloʊz","out":"aʊt","this":"ðɪs"}
def tts(ssml, rate):
    body=json.dumps({"input":{"ssml":ssml},"voice":{"languageCode":"en-US","name":VOICE},
      "audioConfig":{"audioEncoding":"MP3","speakingRate":rate,"sampleRateHertz":24000}}).encode()
    r=urllib.request.Request("https://texttospeech.googleapis.com/v1/text:synthesize",body,{"Content-Type":"application/json","x-goog-api-key":KEY})
    return json.load(urllib.request.urlopen(r))["audioContent"]
def word(w):
    if w in IPA: return f'<speak><phoneme alphabet="ipa" ph="{IPA[w]}">{w}</phoneme>.</speak>'
    return f"<speak>{w}.</speak>"
out={}
for w in W:
    out["w_"+w]=tts(word(w),0.9); out["s_"+w]=tts(word(w),0.65)
for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
    out["l_"+c]=tts(f'<speak><say-as interpret-as="characters">{c}</say-as></speak>',0.95)
out["perfect"]=tts("<speak>Perfect! Great job!</speak>",1.0)
out["good"]=tts("<speak>Good job!</speak>",1.0)
os.makedirs("clips",exist_ok=True)
for k,v in out.items(): open(f"clips/{k}.mp3","wb").write(base64.b64decode(v))
open("audio.js","w").write("window.SB_AUDIO="+json.dumps({k:"data:audio/mpeg;base64,"+v for k,v in out.items()})+";\n")
print(len(out), os.path.getsize("audio.js"))
