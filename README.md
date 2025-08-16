# Flesh API Documentation Generator

## Project Concept 
**Portfolio piece**: API documentation generator that parses OpenAPI/Swagger specs and creates documentation websites. 

**Making it interesting**: Organic/biological aesthetic inspired by body horror and heavy metal. 

## Technical Architecture 
**Language**: Python
**Libraries**: 
    - Use: `json`, `PyYAML` (parsing is rote, focus energy elsewhere)
    - Avoid: Jinaja2 (build custom templating system for learning)

### Project Structure

```
flesh-api-docs/
├── src/
│   ├── parser.py           # OpenAPI spec parsing
│   ├── templating.py       # Custom template engine  
│   ├── generator.py        # Orchestrates everything
│   └── templates/          # HTML template files
├── examples/
│   └── bio-api.yaml        # Sample biological API spec
└── output/                 # Generated documentation sites
```

## Biological Metaphors
- **APIs** = Living organisms with exposed circulatory/nervous systems
- **Endpoints** = Organs/cells that pulse with health
- **GET requests** = Sensory organs (eyes, antennae)
- **POST requests** = Reproductive systems
- **DELETE requests** = Immune responses/controlled necrosis
- **200 responses** = Healthy green pulse
- **404 responses** = Gaps/missing tissue
- **500 responses** = Infected red throb/fever
- **Authentication** = Membrane penetration
- **Rate limiting** = Hostile immune responses

## Key Features to Build
1. **Responsive organic shapes** that adapt to content
2. **Interactive "Try it out"** with organism reactions to API calls
3. **Version comparison** showing evolutionary mutations
4. **Documentation quality scoring** with health metaphors
5. **Search functionality** through the organism's "nervous system"
6. **Customizable themes** for different organism types

## Audio Design (Aspirational)
- Industrial ambient background drone
- Organic interaction sounds (wet, clicking, squelching)
- Status-based audio cues (healthy vs infected "breathing")
- Procedural heartbeat generation based on API health

*This is a portfolio piece showcasing both technical documentation engineering skills and creative aesthetic vision. The goal is to create something that repulses developers in the best possible way while still being actually useful.*