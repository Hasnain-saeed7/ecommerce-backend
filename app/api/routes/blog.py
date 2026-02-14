from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.blog import BlogPost
from app.schemas.blog import BlogPost as BlogPostSchema, BlogPostCreate, BlogPostUpdate

router = APIRouter()

@router.get("/", response_model=List[BlogPostSchema])
def get_blog_posts(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Get all blog posts"""
    posts = db.query(BlogPost).order_by(BlogPost.created_at.desc()).offset(skip).limit(limit).all()
    return posts

@router.get("/{post_id}", response_model=BlogPostSchema)
def get_blog_post(post_id: int, db: Session = Depends(get_db)):
    """Get a single blog post"""
    post = db.query(BlogPost).filter(BlogPost.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Blog post not found")
    return post

@router.post("/", response_model=BlogPostSchema, status_code=status.HTTP_201_CREATED)
def create_blog_post(post: BlogPostCreate, db: Session = Depends(get_db)):
    """Create a new blog post"""
    db_post = BlogPost(**post.dict())
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post

@router.put("/{post_id}", response_model=BlogPostSchema)
def update_blog_post(
    post_id: int,
    post_update: BlogPostUpdate,
    db: Session = Depends(get_db)
):
    """Update a blog post"""
    post = db.query(BlogPost).filter(BlogPost.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Blog post not found")
    
    for key, value in post_update.dict().items():
        setattr(post, key, value)
    
    db.commit()
    db.refresh(post)
    return post

@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_blog_post(post_id: int, db: Session = Depends(get_db)):
    """Delete a blog post"""
    post = db.query(BlogPost).filter(BlogPost.id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Blog post not found")
    
    db.delete(post)
    db.commit()
    return None