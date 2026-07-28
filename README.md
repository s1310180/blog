# The Blogs - Simple Blog System

## Project Overview
This web application is a shared blogging platform that allows users to read and create blog posts[cite: 2]. Users can browse all posts, view posts by a specific author, and filter posts by date[cite: 2]. Registered and authenticated users can create and publish their own blog posts[cite: 2].

## Features & Main User Actions
* **Account Management**: Register a new account and log in to the system[cite: 2].
* **Blog Browsing**: View all blog posts sorted by date (newest first) and read blog post details[cite: 2].
* **Filtering**: Filter posts by a specific author or by a specific creation date[cite: 2].
* **Post Creation**: Registered users can create and save new blog posts via a simple form[cite: 2].

## Main User Flow
1. Open the website[cite: 2].
2. Register or log in to the system[cite: 2].
3. View the latest blog posts sorted by date on the main page[cite: 2].
4. Filter posts by author or specific date as needed[cite: 2].
5. Create a new blog post and save it to the database, which will then be displayed on the main page[cite: 2].

## System Architecture & Data Model

### Architecture Sketch

## API Documentation

| Path | View Function | Arguments | Description |
|---|---|---|---|
| `/blog/` | `post_list` | `request` | Displays a list of all blog posts |
| `/blog//` | `post_detail` | `request`, `post_id` | Displays details of a specific blog post |
| `/blog/new/` | `post_create` | `request` | Displays a dummy form to create a new post |

## Deployment Instructions (Render)

1. Connect your GitHub repository to [Render.com](https://render.com).
2. Create a new **Web Service**.
3. Render will automatically detect the `render.yaml` file and configure:
   - Build Command: `./build.sh`
   - Start Command: `gunicorn <project_name>.wsgi:application`
4. Deploy the service and access the provided URL.