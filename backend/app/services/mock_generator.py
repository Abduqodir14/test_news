import random
from app.schemas.news import NewsCreate


class MockNewsGenerator:
    """Service for generating mock news data"""
    
    TITLES = [
        "Breakthrough in Artificial Intelligence Research",
        "New Climate Change Initiative Launched",
        "Tech Giants Announce Partnership",
        "Economic Markets Show Strong Growth",
        "Revolutionary Medical Treatment Discovered",
        "Space Exploration Reaches New Milestone",
        "Renewable Energy Adoption Accelerates",
        "Cybersecurity Threats on the Rise",
        "Educational Reform Proposal Unveiled",
        "Transportation Innovation Transforms Cities"
    ]
    
    CONTENT_TEMPLATES = [
        "Scientists have made a significant breakthrough in {field}. The research team, led by experts from leading institutions, has discovered new methods that could revolutionize the industry. This development promises to bring substantial benefits to society and opens up new possibilities for future research.",
        "A new initiative has been launched to address {field} challenges. The comprehensive program involves collaboration between government agencies, private sector partners, and academic institutions. Early results show promising outcomes and widespread support from stakeholders.",
        "Industry leaders have announced a groundbreaking partnership in {field}. This collaboration aims to accelerate innovation and create new opportunities for growth. The partnership is expected to have far-reaching implications for the entire sector.",
        "Recent developments in {field} have shown remarkable progress. Experts believe this could be a turning point that will shape the future of the industry. The implications of these changes are being closely monitored by analysts worldwide."
    ]
    
    AUTHORS = [
        "Dr. Sarah Johnson", "Michael Chen", "Prof. Elena Rodriguez", 
        "James Wilson", "Dr. Aisha Patel", "Robert Kim",
        "Dr. Maria Garcia", "David Thompson", "Dr. Lisa Wang"
    ]
    
    CATEGORIES = [
        "technology", "science", "business", "health", 
        "entertainment", "politics", "sports"
    ]
    
    FIELDS = [
        "artificial intelligence", "renewable energy", "biotechnology",
        "quantum computing", "sustainable development", "digital transformation",
        "medical research", "space technology", "environmental science"
    ]
    
    @classmethod
    def generate_mock_news(cls) -> NewsCreate:
        """Generate a single mock news article"""
        title = random.choice(cls.TITLES)
        content_template = random.choice(cls.CONTENT_TEMPLATES)
        field = random.choice(cls.FIELDS)
        content = content_template.format(field=field)
        author = random.choice(cls.AUTHORS)
        category = random.choice(cls.CATEGORIES)
        
        return NewsCreate(
            title=title,
            content=content,
            author=author,
            category=category
        )
