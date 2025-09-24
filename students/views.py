from django.shortcuts import render, redirect 

import requests 

 

API_URL = "http://127.0.0.1:5000/students" 

 

# Home page - list all students 

def home(request): 

    response = requests.get(API_URL) 

    students = response.json() 

    return render(request, 'students/home.html', {'students': students}) 

 

# Add student 

def add_student(request): 

    if request.method == 'POST': 

        name = request.POST['name'] 

        marks = request.POST['marks'] 

        data = {'name': name, 'marks': int(marks)} 

        requests.post(API_URL, json=data) 

        return redirect('home') 

    return render(request, 'students/add_student.html') 

 

# Update student 

def update_student(request, id): 

    if request.method == 'POST': 

        name = request.POST['name'] 

        marks = request.POST['marks'] 

        data = {'name': name, 'marks': int(marks)} 

        requests.put(f"{API_URL}/{id}", json=data) 

        return redirect('home') 

    # GET current student data 

    response = requests.get(f"{API_URL}/{id}") 

    student = response.json() 

    return render(request, 'students/update_student.html', {'student': student}) 

 

# Delete student 

def delete_student(request, id): 

    requests.delete(f"{API_URL}/{id}") 

    return redirect('home') 

 

# Max marks 

def max_marks(request): 

    response = requests.get(f"{API_URL}/maxmarks") 

    students = response.json() 

    return render(request, 'students/home.html', {'students': students, 'info': 'Max Marks'}) 

 

# Min marks 

def min_marks(request): 

    response = requests.get(f"{API_URL}/minmarks") 

    students = response.json() 

    return render(request, 'students/home.html', {'students': students, 'info': 'Min Marks'}) 

 

# Search student 

def search_student(request): 

    if request.method == 'POST': 

        search_type = request.POST['type'] 

        query = request.POST['query'] 

        if search_type == 'name': 

            response = requests.get(f"{API_URL}/search/name/{query}") 

        else: 

            response = requests.get(f"{API_URL}/search/marks/{query}") 

        students = response.json() 

        return render(request, 'students/home.html', {'students': students, 'info': f'Search Results: {query}'}) 

    return redirect('home') 