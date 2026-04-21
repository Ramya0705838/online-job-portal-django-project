from django.shortcuts import render

def job_list(request):
    # temporary dummy data (so page works)
    jobs = [
        {'id': 1, 'title': 'Software Engineer'},
        {'id': 2, 'title': 'Data Analyst'},
    ]
    return render(request, 'job_list.html', {'jobs': jobs})


def apply_job(request, job_id):
    return render(request, 'apply.html', {'job_id': job_id})