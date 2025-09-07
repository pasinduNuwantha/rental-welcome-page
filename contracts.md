# API Contracts & Integration Plan - Luxury Dress Rental

## Current Mock Data Structure (frontend/src/data/mockDresses.js)
```javascript
{
  id: 1,
  name: "Celestial Elegance",
  description: "A breathtaking evening gown with intricate beadwork and flowing silhouette.",
  image: "https://images.unsplash.com/...",
  themeColor: "#1a1a2e",
  accentColor: "#16213e"
}
```

## Backend API Endpoints

### 1. Dress Management
- **GET /api/dresses** - Get all featured dresses
- **GET /api/dresses/{id}** - Get specific dress details
- **POST /api/dresses** - Add new dress (admin)
- **PUT /api/dresses/{id}** - Update dress (admin)
- **DELETE /api/dresses/{id}** - Delete dress (admin)

### 2. User Authentication (Future)
- **POST /api/auth/register** - User registration
- **POST /api/auth/login** - User login
- **GET /api/auth/profile** - Get user profile

### 3. Rental System (Future)
- **POST /api/rentals** - Create rental booking
- **GET /api/rentals/user/{id}** - Get user rentals
- **PUT /api/rentals/{id}** - Update rental status

## MongoDB Models

### Dress Model
```python
class Dress(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    description: str
    image: str
    theme_color: str
    accent_color: str
    price_per_day: float
    size_available: List[str]
    category: str = "evening"
    is_featured: bool = True
    is_available: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)
```

### User Model (Future)
```python
class User(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    email: str
    password_hash: str
    full_name: str
    phone: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
```

## Frontend Integration Changes

### 1. Replace Mock Data
- Remove `mockDresses.js`
- Create `api/dressesApi.js` with axios calls
- Update `DressCarousel.jsx` to use API data
- Add loading states and error handling

### 2. API Service Structure
```javascript
// api/dressesApi.js
const API_BASE = process.env.REACT_APP_BACKEND_URL + '/api';

export const dressesApi = {
  getAllDresses: () => axios.get(`${API_BASE}/dresses`),
  getDressById: (id) => axios.get(`${API_BASE}/dresses/${id}`)
};
```

### 3. State Management Updates
- Add loading states in `LuxuryWelcome.jsx`
- Handle API errors gracefully
- Implement skeleton loading for carousel

## Implementation Priority

### Phase 1: Core Backend
1. ✅ Setup FastAPI dress endpoints
2. ✅ Create MongoDB dress model
3. ✅ Populate database with dress data
4. ✅ Test API endpoints

### Phase 2: Frontend Integration
1. ✅ Create API service layer
2. ✅ Replace mock data with API calls
3. ✅ Add loading/error states
4. ✅ Test full integration

### Phase 3: Future Enhancements
- User authentication system
- Rental booking functionality
- Admin panel for dress management
- Search and filter capabilities

## Data Migration Plan
- Transfer current mock dress data to MongoDB
- Maintain same structure for seamless frontend integration
- Add additional fields (price, sizes, availability) for future features

## Testing Strategy
1. Backend API testing with curl/postman
2. Frontend integration testing
3. End-to-end carousel functionality
4. Error handling validation