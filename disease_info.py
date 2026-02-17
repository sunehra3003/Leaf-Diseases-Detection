DISEASE_INFO = {

    # HEALTHY CLASSES
    "Tomato_healthy": {
        "type": "Healthy",
        "severity": "None",
        "symptoms": ["Leaf looks green", "No visible disease spots", "No discoloration"],
        "causes": ["No infection"],
        "treatment": ["No treatment required"]
    },
    "Potato___healthy": {
        "type": "Healthy",
        "severity": "None",
        "symptoms": ["Leaf is fresh and uniform", "No lesions or fungal patches"],
        "causes": ["No infection"],
        "treatment": ["Plant is healthy"]
    },
    "Pepper__bell___healthy": {
        "type": "Healthy",
        "severity": "None",
        "symptoms": ["Normal leaf structure", "No spotting or wilting"],
        "causes": ["No infection"],
        "treatment": ["No treatment needed"]
    },
    "Rice_Healthy": {
        "type": "Healthy",
        "severity": "None",
        "symptoms": ["Green and clean leaves", "No fungal or bacterial patches"],
        "causes": ["No infection"],
        "treatment": ["Crop is healthy"]
    },

    # ------------------- TOMATO DISEASES -------------------

    "Tomato_Bacterial_spot": {
        "type": "Bacterial",
        "severity": "Moderate",
        "symptoms": [
            "Small water-soaked spots",
            "Yellow halos around lesions",
            "Brown scabs on leaf surface"
        ],
        "causes": ["Xanthomonas bacteria"],
        "treatment": [
            "Copper-based bactericides",
            "Remove infected leaves",
            "Avoid overhead irrigation"
        ]
    },

    "Tomato_Early_blight": {
        "type": "Fungal",
        "severity": "Moderate",
        "symptoms": [
            "Dark concentric rings",
            "Yellowing edges of leaves",
            "Brown dead patches"
        ],
        "causes": ["Alternaria solani fungus"],
        "treatment": [
            "Use fungicides (Chlorothalonil, Mancozeb)",
            "Improve air circulation",
            "Remove infected debris"
        ]
    },

    "Tomato_Late_blight": {
        "type": "Fungal",
        "severity": "Severe",
        "symptoms": [
            "Large dark water-soaked lesions",
            "White mold on underside",
            "Rapid leaf collapse"
        ],
        "causes": ["Phytophthora infestans"],
        "treatment": [
            "Apply fungicides immediately",
            "Destroy infected plants",
            "Avoid moisture on leaves"
        ]
    },

    "Tomato_Leaf_Mold": {
        "type": "Fungal",
        "severity": "Moderate",
        "symptoms": [
            "Yellow spots on upper leaf surface",
            "Olive-green velvety mold beneath",
            "Leaf curling"
        ],
        "causes": ["Fulvia fulva fungus"],
        "treatment": [
            "Improve air circulation",
            "Use sulfur-based sprays"
        ]
    },

    "Tomato_Septoria_leaf_spot": {
        "type": "Fungal",
        "severity": "Moderate",
        "symptoms": [
            "Tiny dark spots with light centers",
            "Premature leaf drop",
            "Spreading circular lesions"
        ],
        "causes": ["Septoria lycopersici"],
        "treatment": [
            "Apply preventive fungicides",
            "Remove lower infected leaves"
        ]
    },

    "Tomato_Spider_mites_Two_spotted_spider_mite": {
        "type": "Pest",
        "severity": "Moderate",
        "symptoms": [
            "Fine speckling on leaves",
            "Webbing under leaves",
            "Yellow drying foliage"
        ],
        "causes": ["Two-spotted spider mites"],
        "treatment": [
            "Use miticides",
            "Increase humidity",
            "Wash leaves with water"
        ]
    },

    "Tomato__Target_Spot": {
        "type": "Fungal",
        "severity": "Moderate",
        "symptoms": [
            "Circular dark lesions",
            "Yellow surrounding rings",
            "Leaf drop"
        ],
        "causes": ["Corynespora cassiicola"],
        "treatment": [
            "Apply fungicides",
            "Remove affected leaves"
        ]
    },

    "Tomato__Tomato_YellowLeaf__Curl_Virus": {
        "type": "Viral",
        "severity": "Severe",
        "symptoms": [
            "Upward curling leaves",
            "Bright yellowing",
            "Stunted plant growth"
        ],
        "causes": ["Whitefly-transmitted virus"],
        "treatment": [
            "Control whiteflies",
            "Remove infected plants",
            "Use resistant varieties"
        ]
    },

    "Tomato__Tomato_mosaic_virus": {
        "type": "Viral",
        "severity": "Moderate",
        "symptoms": [
            "Mosaic light/dark green patches",
            "Leaf distortion",
            "Reduced fruit quality"
        ],
        "causes": ["TMV virus"],
        "treatment": [
            "Disinfect tools",
            "Remove infected plants"
        ]
    },

    # ------------------- POTATO DISEASES -------------------

    "Potato___Early_blight": {
        "type": "Fungal",
        "severity": "Moderate",
        "symptoms": ["Bullseye lesions", "Dry brown spots"],
        "causes": ["Alternaria solani"],
        "treatment": ["Fungicides", "Crop rotation"]
    },

    "Potato___Late_blight": {
        "type": "Fungal",
        "severity": "Severe",
        "symptoms": ["Black wet lesions", "White fungal growth"],
        "causes": ["Phytophthora infestans"],
        "treatment": ["Immediate fungicide", "Destroy infected plants"]
    },

    # ------------------- PEPPER DISEASES -------------------

    "Pepper__bell___Bacterial_spot": {
        "type": "Bacterial",
        "severity": "Moderate",
        "symptoms": ["Dark water-soaked spots", "Yellow rings"],
        "causes": ["Xanthomonas bacteria"],
        "treatment": ["Copper sprays"]
    },

    # ------------------- RICE DISEASES -------------------

    "Rice_Bacterial_Leaf_Blight": {
        "type": "Bacterial",
        "severity": "Severe",
        "symptoms": ["Yellow drying from tip", "Water-soaked streaks"],
        "causes": ["Xanthomonas oryzae"],
        "treatment": ["Resistant varieties", "Balanced fertilization"]
    },

    "Rice_Brown_Spot": {
        "type": "Fungal",
        "severity": "Moderate",
        "symptoms": ["Brown oval lesions", "Chlorosis"],
        "causes": ["Bipolaris oryzae"],
        "treatment": ["Fungicides", "Nitrogen management"]
    },

    "Rice_Leaf_Blast": {
        "type": "Fungal",
        "severity": "Severe",
        "symptoms": ["Diamond-shaped lesions", "Brown borders"],
        "causes": ["Magnaporthe oryzae"],
        "treatment": ["Fungicidal sprays", "Avoid excess nitrogen"]
    },

    "Rice_Sheath_Blight": {
        "type": "Fungal",
        "severity": "Moderate",
        "symptoms": ["Irregular lesions on sheath", "Fungal sclerotia"],
        "causes": ["Rhizoctonia solani"],
        "treatment": ["Crop spacing", "Fungicides"]
    },

    "Rice_Narrow_Brown_Leaf_Spot": {
        "type": "Fungal",
        "severity": "Mild",
        "symptoms": ["Narrow brown streaks"],
        "causes": ["Fungal pathogen"],
        "treatment": ["Fungicides"]
    },

    "Rice_Leaf_Scald": {
        "type": "Fungal",
        "severity": "Moderate",
        "symptoms": ["Burn-like patches"],
        "causes": ["Gloeosporium fungus"],
        "treatment": ["Improve drainage"]
    },

    "Rice_Hispa": {
        "type": "Pest",
        "severity": "Moderate",
        "symptoms": ["Scratched leaf surface", "Mining damage"],
        "causes": ["Hispa beetle"],
        "treatment": ["Insecticides", "Remove infected leaves"]
    }
}
