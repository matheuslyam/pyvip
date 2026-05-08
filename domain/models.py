from sqlalchemy import Column, Integer, String, Float, Date, DateTime, Enum
import enum
from datetime import datetime
from .database import Base, engine

class PlatformEnum(enum.Enum):
    FB = "facebook"
    GSHEETS = "google_sheets"
    # Future: GOOGLE_ADS, TIKTOK, etc.

class Integration(Base):
    __tablename__ = "integrations"

    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(String, index=True) # For multi-tenant support
    platform = Column(Enum(PlatformEnum), default=PlatformEnum.FB)
    ad_account_id = Column(String) # For GSHEETS, this can be the Sheet Name or ignored
    access_token = Column(String) # For GSHEETS, this stores the Public URL (Encrypted? Maybe not strictly necessary if public, but consistent)
    last_sync = Column(DateTime, nullable=True)
    
class MarketingMetric(Base):
    __tablename__ = "marketing_metrics"

    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(String, index=True)
    date = Column(Date, index=True)
    platform = Column(Enum(PlatformEnum), default=PlatformEnum.FB)
    
    # Dimensions
    campaign_id = Column(String, nullable=True)
    campaign_name = Column(String, nullable=True)
    adset_name = Column(String, nullable=True)
    ad_id = Column(String, nullable=True) # New: Link to Ad ID
    ad_name = Column(String, nullable=True)
    creative_name = Column(String, nullable=True) # New: Store Creative Name (e.g. Img_01)
    
    # KPIs
    spend = Column(Float, default=0.0)
    impressions = Column(Integer, default=0)
    clicks = Column(Integer, default=0)
    link_clicks = Column(Integer, default=0)
    
    # Validation / Results
    conversions = Column(Integer, default=0)
    conversion_type = Column(String, nullable=True) # e.g. "Conversas iniciadas"
    cpr = Column(Float, default=0.0) # Cost per Result
    
    # New Metrics (User Requested)
    reach = Column(Integer, default=0)
    frequency = Column(Float, default=0.0)
    unique_clicks = Column(Integer, default=0) # Unique Inline Link Clicks
    unique_ctr = Column(Float, default=0.0) # Unique Inline Link Click CTR
    revenue = Column(Float, default=0.0) # Total value of purchases

    # Metadata
    updated_at = Column(DateTime, default=datetime.utcnow)

# Create tables
Base.metadata.create_all(bind=engine)
