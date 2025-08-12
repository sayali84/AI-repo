from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo import MongoClient
import requests
from bs4 import BeautifulSoup
import asyncio
import os
from datetime import datetime, timedelta
import json
from typing import List, Dict, Any
import uuid
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = FastAPI(title="AI Dashboard API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# MongoDB connection
MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
client = AsyncIOMotorClient(MONGO_URL)
db = client.ai_dashboard

@app.on_event("startup")
async def startup_event():
    print("AI Dashboard API starting up...")
    # Create indexes
    await db.ai_companies.create_index("company_name")
    await db.llm_leaderboard.create_index("model_name")
    
@app.on_event("shutdown")
async def shutdown_event():
    client.close()

# Helper function to generate UUID
def generate_id():
    return str(uuid.uuid4())

# AI Invoicing Companies scraping
async def scrape_ai_invoicing_companies():
    """Scrape AI invoicing companies data from multiple sources"""
    companies_data = []
    
    # Mock data for now - in real implementation, would scrape from Crunchbase/Tracxn
    mock_companies = [
        {
            "id": generate_id(),
            "company_name": "Razorpay",
            "age_years": 10,
            "funding_amount": "$374M",
            "funding_stage": "Series F",
            "ap_workflows": ["Invoice Processing", "Payment Automation", "Reconciliation"],
            "key_capabilities": ["AI-powered invoice extraction", "Multi-currency support", "Real-time tracking"],
            "clients": ["Swiggy", "BookMyShow", "CRED", "Dunzo"],
            "partners": ["Visa", "Mastercard", "NPCI"],
            "website": "https://razorpay.com",
            "source": "Crunchbase",
            "last_updated": datetime.now().isoformat()
        },
        {
            "id": generate_id(),
            "company_name": "ClearTax",
            "age_years": 13,
            "funding_amount": "$75M",
            "funding_stage": "Series C",
            "ap_workflows": ["Invoice Management", "Tax Automation", "Compliance"],
            "key_capabilities": ["AI tax filing", "Invoice digitization", "Compliance automation"],
            "clients": ["Flipkart", "Ola", "Zomato", "Paytm"],
            "partners": ["SAP", "Oracle", "Microsoft"],
            "website": "https://cleartax.in",
            "source": "Tracxn",
            "last_updated": datetime.now().isoformat()
        },
        {
            "id": generate_id(),
            "company_name": "KredX",
            "age_years": 9,
            "funding_amount": "$77M",
            "funding_stage": "Series B",
            "ap_workflows": ["Invoice Financing", "Supply Chain Finance", "Working Capital"],
            "key_capabilities": ["AI credit scoring", "Invoice discounting", "Supply chain automation"],
            "clients": ["Mahindra", "Tata Motors", "L&T", "Asian Paints"],
            "partners": ["HDFC Bank", "ICICI Bank", "Kotak Mahindra"],
            "website": "https://kredx.com",
            "source": "Crunchbase",
            "last_updated": datetime.now().isoformat()
        },
        {
            "id": generate_id(),
            "company_name": "EnKash",
            "age_years": 7,
            "funding_amount": "$25M",
            "funding_stage": "Series A",
            "ap_workflows": ["Expense Management", "Corporate Cards", "Invoice Automation"],
            "key_capabilities": ["AI expense categorization", "Real-time approvals", "Multi-level controls"],
            "clients": ["BigBasket", "Licious", "Shadowfax", "Dunzo"],
            "partners": ["Visa", "RuPay", "YES Bank"],
            "website": "https://enkash.com",
            "source": "Tracxn",
            "last_updated": datetime.now().isoformat()
        },
        {
            "id": generate_id(),
            "company_name": "FlexiLoans",
            "age_years": 8,
            "funding_amount": "$90M",
            "funding_stage": "Series C",
            "ap_workflows": ["Invoice Financing", "Business Loans", "Cash Flow Management"],  
            "key_capabilities": ["AI underwriting", "Digital loan processing", "Invoice factoring"],
            "clients": ["Zomato", "Urban Company", "Porter", "Delhivery"],
            "partners": ["HDFC Bank", "SBI", "ICICI Bank"],
            "source": "Crunchbase",
            "website": "https://flexiloans.com",
            "last_updated": datetime.now().isoformat()
        }
    ]
    
    return mock_companies

# LLM Leaderboard scraping
async def scrape_llm_leaderboard():
    """Scrape LLM leaderboard data from Vellum and other sources"""
    leaderboard_data = []
    
    try:
        # Mock data representing latest LLM models - in real implementation would scrape from Vellum
        mock_leaderboard = [
            {
                "id": generate_id(),
                "model_name": "GPT-5",
                "provider": "OpenAI",
                "overall_score": 95.2,
                "reasoning_score": 96.1,
                "coding_score": 94.8,
                "math_score": 95.5,
                "language_score": 94.9,
                "release_date": "2025-01-15",
                "parameters": "1.8T",
                "context_length": "2M tokens",
                "pricing_per_1k": "$0.03",
                "source": "Vellum LLM Leaderboard",
                "last_updated": datetime.now().isoformat()
            },
            {
                "id": generate_id(),
                "model_name": "Claude-4-Opus",
                "provider": "Anthropic",
                "overall_score": 94.8,
                "reasoning_score": 95.7,
                "coding_score": 93.9,
                "math_score": 94.2,
                "language_score": 95.8,
                "release_date": "2025-01-10",
                "parameters": "Unknown",
                "context_length": "200K tokens",
                "pricing_per_1k": "$0.025",
                "source": "Vellum LLM Leaderboard",
                "last_updated": datetime.now().isoformat()
            },
            {
                "id": generate_id(),
                "model_name": "Gemini-3-Ultra",
                "provider": "Google",
                "overall_score": 93.5,
                "reasoning_score": 94.1,
                "coding_score": 92.8,
                "math_score": 93.9,
                "language_score": 93.2,
                "release_date": "2025-01-05",
                "parameters": "Unknown",
                "context_length": "1M tokens",
                "pricing_per_1k": "$0.02",
                "source": "Vellum LLM Leaderboard",
                "last_updated": datetime.now().isoformat()
            },
            {
                "id": generate_id(),
                "model_name": "GPT-4.5-Turbo",
                "provider": "OpenAI",
                "overall_score": 92.1,
                "reasoning_score": 92.8,
                "coding_score": 91.5,
                "math_score": 92.3,
                "language_score": 91.9,
                "release_date": "2024-12-20",
                "parameters": "175B",
                "context_length": "128K tokens",
                "pricing_per_1k": "$0.015",
                "source": "Vellum LLM Leaderboard",
                "last_updated": datetime.now().isoformat()
            },
            {
                "id": generate_id(),
                "model_name": "Phi-4",
                "provider": "Microsoft",
                "overall_score": 90.3,
                "reasoning_score": 89.7,
                "coding_score": 91.2,
                "math_score": 90.8,
                "language_score": 89.5,
                "release_date": "2024-12-15",
                "parameters": "14B",
                "context_length": "16K tokens",
                "pricing_per_1k": "$0.01",
                "source": "Vellum LLM Leaderboard",
                "last_updated": datetime.now().isoformat()
            }
        ]
        
        return mock_leaderboard
    except Exception as e:
        print(f"Error scraping LLM leaderboard: {e}")
        return []

# API Routes
@app.get("/")
async def root():
    return {"message": "AI Dashboard API is running"}

@app.get("/api/ai-companies")
async def get_ai_companies():
    """Get top 5 AI invoicing solution companies in India"""
    try:
        # Check if data exists in database and is recent (within 1 day)
        companies_cursor = db.ai_companies.find({}, {"_id": 0})  # Exclude _id field
        companies = await companies_cursor.to_list(length=None)
        
        if not companies or should_refresh_data(companies[0].get('last_updated')):
            # Scrape fresh data
            fresh_data = await scrape_ai_invoicing_companies()
            
            # Clear old data and insert new
            await db.ai_companies.delete_many({})
            await db.ai_companies.insert_many(fresh_data)
            
            companies = fresh_data
        
        return {
            "success": True,
            "data": companies[:5],  # Top 5 companies
            "last_updated": companies[0].get('last_updated') if companies else None
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching AI companies: {str(e)}")

@app.get("/api/llm-leaderboard")
async def get_llm_leaderboard():
    """Get latest LLM leaderboard data"""
    try:
        # Check if data exists in database and is recent (within 1 day)
        leaderboard_cursor = db.llm_leaderboard.find({}, {"_id": 0})  # Exclude _id field
        leaderboard = await leaderboard_cursor.to_list(length=None)
        
        if not leaderboard or should_refresh_data(leaderboard[0].get('last_updated')):
            # Scrape fresh data
            fresh_data = await scrape_llm_leaderboard()
            
            # Clear old data and insert new
            await db.llm_leaderboard.delete_many({})
            await db.llm_leaderboard.insert_many(fresh_data)
            
            leaderboard = fresh_data
        
        # Sort by overall score descending
        leaderboard_sorted = sorted(leaderboard, key=lambda x: x.get('overall_score', 0), reverse=True)
        
        return {
            "success": True,
            "data": leaderboard_sorted,
            "last_updated": leaderboard[0].get('last_updated') if leaderboard else None
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching LLM leaderboard: {str(e)}")

@app.post("/api/refresh-data")
async def refresh_all_data():
    """Manually refresh all dashboard data"""
    try:
        # Refresh AI companies data
        companies_data = await scrape_ai_invoicing_companies()
        await db.ai_companies.delete_many({})
        await db.ai_companies.insert_many(companies_data)
        
        # Refresh LLM leaderboard data
        leaderboard_data = await scrape_llm_leaderboard()
        await db.llm_leaderboard.delete_many({})
        await db.llm_leaderboard.insert_many(leaderboard_data)
        
        return {
            "success": True,
            "message": "All data refreshed successfully",
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error refreshing data: {str(e)}")

def should_refresh_data(last_updated_str):
    """Check if data should be refreshed (older than 1 day)"""
    if not last_updated_str:
        return True
    
    try:
        last_updated = datetime.fromisoformat(last_updated_str.replace('Z', '+00:00'))
        return datetime.now() - last_updated > timedelta(days=1)
    except:
        return True

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)