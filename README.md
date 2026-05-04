# Homeopathic Assistant

A comprehensive desktop application for homeopathic practitioners to manage patient records and recommend remedies based on symptom matching using Kent's Repertory.

## Overview

Homeopathic Assistant is a full-featured clinical management system designed specifically for homeopathic practice. It enables practitioners to maintain detailed patient records, track consultation history, and leverage Kent's Repertory for evidence-based remedy recommendations. The system integrates classical homeopathic principles with modern technology for efficient clinical workflows.

## Features

- **Patient Management**
  - Add, edit, and view patient records
  - Search for patients by ID or name
  - Store comprehensive patient information including medical history and constitution type
  - Track consultation history with timestamped records

- **Remedy Recommendation Engine**
  - Full-text search through Kent's Repertory
  - Match remedies based on patient symptoms
  - Support for thermal type classification (Hot/Cold/Neutral constitutions)
  - Ranked results with color-coded match levels
  - Browse complete remedy descriptions with links to classical references

- **Data Management**
  - Import and index Kent's Repertory into MySQL
  - Full-text search optimization for fast remedy queries
  - Persistent storage of all patient data and consultation records

## Requirements

- **Python 3.8+**
- **MySQL Server** 5.7+
- **PyQt6** (GUI framework)
- **mysql-connector-python** (Database driver)

## Installation & Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Create Database

Create a MySQL database and import the schema:

```sql
CREATE DATABASE IF NOT EXISTS homoeo;
USE homoeo;

-- Remedies table: stores homeopathic remedy information
CREATE TABLE remedies (
    id INT AUTO_INCREMENT PRIMARY KEY,
    abbreviation VARCHAR(20) UNIQUE NOT NULL,
    name VARCHAR(255),
    full_name VARCHAR(255),
    INDEX idx_abbreviation (abbreviation)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Chapters table: top-level categories in Kent's Repertory
CREATE TABLE chapters (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) UNIQUE NOT NULL,
    description TEXT,
    INDEX idx_name (name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Rubrics table: hierarchical symptoms and conditions (the repertory structure)
CREATE TABLE rubrics (
    id INT AUTO_INCREMENT PRIMARY KEY,
    chapter_id INT NOT NULL,
    path TEXT NOT NULL,
    level INT DEFAULT 1,
    parent_id INT,
    FOREIGN KEY (chapter_id) REFERENCES chapters(id) ON DELETE CASCADE,
    FOREIGN KEY (parent_id) REFERENCES rubrics(id) ON DELETE CASCADE,
    FULLTEXT KEY ft_path (path),
    INDEX idx_chapter (chapter_id),
    INDEX idx_parent (parent_id),
    INDEX idx_level (level)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Rubric-Remedy junction table: links remedies to symptom rubrics (many-to-many)
CREATE TABLE rubric_remedy (
    rubric_id INT NOT NULL,
    remedy_id INT NOT NULL,
    PRIMARY KEY (rubric_id, remedy_id),
    FOREIGN KEY (rubric_id) REFERENCES rubrics(id) ON DELETE CASCADE,
    FOREIGN KEY (remedy_id) REFERENCES remedies(id) ON DELETE CASCADE,
    INDEX idx_remedy (remedy_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Patients table: patient demographics and medical information
CREATE TABLE patients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(255) NOT NULL,
    age INT,
    gender ENUM('Male', 'Female', 'Other'),
    phone VARCHAR(20),
    email VARCHAR(255),
    address TEXT,
    constitution VARCHAR(50),
    medical_history TEXT,
    allergies TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_patient_id (patient_id),
    INDEX idx_name (name),
    FULLTEXT KEY ft_search (name, email)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Consultations table: tracks individual consultation records
CREATE TABLE consultations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT NOT NULL,
    consultation_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    symptoms TEXT NOT NULL,
    thermal_type VARCHAR(50),
    prescribed_remedy VARCHAR(255),
    dosage VARCHAR(100),
    potency VARCHAR(50),
    notes TEXT,
    FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
    INDEX idx_patient (patient_id),
    INDEX idx_date (consultation_date),
    FULLTEXT KEY ft_symptoms (symptoms)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

### 3. Configure Database Connection

Update `config.py` with your MySQL credentials:

```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'your_mysql_user',
    'password': 'your_mysql_password',
    'database': 'homoeo',
    'raise_on_warnings': True
}
```

### 4. Prepare Kent's Repertory Data

Place the `kent.txt` file in the project root directory. This file should contain Kent's Repertory in text format.

### 5. Import Kent's Repertory

Run the import script to populate the remedy database (this may take several minutes):

```bash
python import_kent.py
```

This script will:
- Parse the kent.txt file
- Extract remedy abbreviations and symptom rubrics
- Build the hierarchical structure in the MySQL database
- Create full-text search indexes for fast queries

### 6. Start the Application

```bash
python main.py
```

## Usage Guide

### Adding a New Patient

1. Click **"Add Patient"** in the main window
2. Fill in the patient information form:
   - Name, age, gender, contact details
   - Medical history and allergies
   - Constitutional type (Hot, Cold, Neutral)
3. Click **"Save"** to create the patient
4. A unique **Patient ID** will be automatically generated

### Viewing Patient Records

1. Open the **"Patient List"** tab
2. Browse all patients or use the search bar to find by ID or name
3. Click on a patient to view their complete record and consultation history
4. Edit patient information by clicking **"Edit"** button

### Finding Remedies

1. Go to the **"Remedy Finder"** tab
2. Enter symptoms (one per line)
3. Optionally select the patient's thermal type:
   - **Hot**: Heat-seeking, warm-blooded patients
   - **Cold**: Cold-seeking, feel chilly patients
   - **Neutral**: Patients with no marked thermal preference
4. Click **"Find Remedies"** to search Kent's Repertory
5. View ranked results with color-coded match levels:
   - **Green**: Strong match (remedy covers most symptoms)
   - **Yellow**: Partial match
   - **Red**: Weak match
6. Click on a remedy to view its full description and classical references

### Browsing Kent's Repertory

1. Use the **"Remedy Browser"** to explore the complete repertory structure
2. Navigate through chapters and rubrics hierarchically
3. View all remedies linked to each symptom

## Project Structure

```
HomoeoPathyASSistance-fullCLinical-system/
├── main.py                          # Application entry point
├── main_window.py                   # Main GUI window
├── config.py                        # Database configuration
├── database.py                      # Database connection manager
├── patient_service.py               # Patient data operations
├── remedy_service.py                # Remedy search operations
├── patient_form.py                  # Patient entry form UI
├── patient_list.py                  # Patient list view UI
├── remedy_finder.py                 # Remedy search interface
├── patient_details_dialog.py        # Patient details view
├── import_kent.py                   # Kent's Repertory import script
├── requirements.txt                 # Python dependencies
├── README.md                        # This file
└── kent.txt                         # Kent's Repertory data file (to be added)
```

## Database Schema Overview

### Core Tables

| Table | Purpose |
|-------|---------|
| `patients` | Patient demographic and medical information |
| `consultations` | Individual consultation records per patient |
| `remedies` | Homeopathic remedy reference data |
| `chapters` | Top-level categories of Kent's Repertory |
| `rubrics` | Hierarchical symptoms and conditions |
| `rubric_remedy` | Links between symptoms and remedies (many-to-many) |

### Key Features

- **Full-Text Search**: Optimized FULLTEXT indexes on rubric paths and symptom descriptions for fast remedy lookups
- **Hierarchical Structure**: Rubrics support parent-child relationships for organizing symptoms by category
- **Referential Integrity**: Foreign keys ensure data consistency between patients, consultations, and remedy data
- **UTF-8 Support**: All tables configured for international character support

## Technologies Used

- **GUI Framework**: PyQt6
- **Database**: MySQL 5.7+
- **Language**: Python 3.8+
- **Search Engine**: MySQL Full-Text Search
- **Data Source**: Kent's Repertory

## Features Highlights

✨ **Evidence-Based Recommendations**: Uses classical Kent's Repertory for remedy selection
✨ **Thermal Classification**: Accounts for patient constitution in remedy matching
✨ **Complete Patient History**: Maintains comprehensive consultation records
✨ **Fast Searches**: Full-text indexing for instant remedy lookup
✨ **Professional UI**: Intuitive PyQt6 interface designed for clinical use

## System Requirements

- **OS**: Windows, macOS, or Linux
- **RAM**: Minimum 2GB (4GB recommended)
- **Storage**: 500MB for Kent's Repertory data
- **Internet**: Not required (fully offline capable)

## Performance Notes

- Initial Kent's Repertory import may take 10-15 minutes depending on system performance
- Subsequent remedy searches are optimized with full-text indexes
- Patient data management is instantaneous
- Database connection pooling ensures responsive UI

## Future Enhancements

- [ ] Remedy combination analysis
- [ ] Prescription history analytics
- [ ] Follow-up case management
- [ ] Multi-language support
- [ ] Cloud backup capabilities
- [ ] Mobile companion app
- [ ] Advanced reporting features

## Troubleshooting

### Database Connection Issues
- Verify MySQL server is running
- Check credentials in `config.py`
- Ensure `homoeo` database exists with proper schema

### Import Script Fails
- Verify `kent.txt` is in the project root
- Check MySQL user has CREATE/INSERT privileges
- Review error messages in console output

### Slow Remedy Search
- Ensure full-text indexes are created (run schema again)
- Verify MySQL has sufficient memory allocation

## Contributing

Contributions are welcome! Please ensure:
- Code follows the existing style
- Database migrations are included for schema changes
- All features are tested with sample data

## License

This project is provided as-is for use by homeopathic practitioners and students.

## Support

For issues, questions, or feature requests, please open an issue on the GitHub repository.

---

**Note**: This application is designed to support homeopathic practitioners in their clinical work. Always follow classical principles and local regulations when using this system for patient care.
