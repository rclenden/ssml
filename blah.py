import boto3
import time

# === CONFIGURE THESE ===
BUCKET_NAME = "your-bucket-name"   # ← change to your actual S3 bucket
VOICE = "Maxim"                    # or "Tatyana"

polly = boto3.client('polly')

with open('test.ssml', 'r', encoding='utf-8') as f:
    ssml_text = f.read()

response = polly.start_speech_synthesis_task(
    OutputFormat='mp3',
    VoiceId=VOICE,
    TextType='ssml',
    Text=ssml_text,
    OutputS3BucketName=BUCKET_NAME,
    OutputS3KeyPrefix='test-russian'
)

task_id = response['SynthesisTask']['TaskId']
print(f"✅ Task started: {task_id}")

# Wait until it's ready and show the link
while True:
    task = polly.get_speech_synthesis_task(TaskId=task_id)
    status = task['SynthesisTask']['TaskStatus']
    if status == 'completed':
        print("✅ Done! Download here:")
        print(task['SynthesisTask']['OutputUri'])
        break
    elif status == 'failed':
        print("❌ Failed:", task['SynthesisTask'].get('TaskStatusReason'))
        break
    time.sleep(5)