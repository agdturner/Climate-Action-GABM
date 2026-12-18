"""
Education module for Climate-Action-GABM.
"""

# Standard library imports
from enum import Enum
import logging
from typing import Dict
# Local imports
from gabm.abm.attributes.education import Education
from gabm.abm.attribute import GABMAttributeID, GABMAttributeMap
from cag.abm.attributes.enum_id import KeywordFriendlyEnumMeta

class EducationID(GABMAttributeID, Enum, metaclass=KeywordFriendlyEnumMeta):
    """Identifier for CAG's survey education categories, not GABM's codebook."""
    UNKNOWN = 0
    NO_FORMAL_QUALIFICATIONS = 1
    YOUTH_TRAINING_CERTIFICATE = 2
    RECOGNISED_TRADE_APPRENTICESHIP = 3
    CLERICAL_AND_COMMERCIAL = 4
    CITY_AND_GUILDS_CERTIFICATE = 5
    CITY_AND_GUILDS_CERTIFICATE_ADVANCED = 6
    ONC = 7
    CSE_GRADES_2_5 = 8
    CSE_GRADE_1_GCE_O_LEVEL_GCSE_SCHOOL_CERTIFICATE = 9
    SCOTTISH_ORDINARY_LOWER_CERTIFICATE = 10
    GCE_A_LEVEL_OR_HIGHER_CERTIFICATE = 11
    SCOTTISH_HIGHER_CERTIFICATE = 12
    NURSING_QUALIFICATION = 13
    TEACHING_QUALIFICATION = 14
    UNIVERSITY_DIPLOMA = 15
    UNIVERSITY_OR_CNAA_FIRST_DEGREE = 16
    UNIVERSITY_OR_CNAA_HIGHER_DEGREE = 17
    OTHER_TECHNICAL_PROFESSIONAL_OR_HIGHER_QUALIFICATION = 18

    def __init__(self, education_id: int):
        super().__init__(education_id)

class SurveyEducationMap(GABMAttributeMap):
    """
    A mapping of EducationIds to Education.

    By default, the map is initialized as follows::

        items: Dict[EducationID, Education] = {
            EducationID.UNKNOWN: Education(EducationID.UNKNOWN, "unknown"),
            EducationID.NO_FORMAL_QUALIFICATIONS: Education(EducationID.NO_FORMAL_QUALIFICATIONS, "no formal qualifications"),
            EducationID.YOUTH_TRAINING_CERTIFICATE: Education(EducationID.YOUTH_TRAINING_CERTIFICATE, "youth training certificate/skillseekers"),
            EducationID.RECOGNISED_TRADE_APPRENTICESHIP: Education(EducationID.RECOGNISED_TRADE_APPRENTICESHIP, "recognised trade apprenticeship completed"),
            EducationID.CLERICAL_AND_COMMERCIAL: Education(EducationID.CLERICAL_AND_COMMERCIAL, "clerical and commercial"),
            EducationID.CITY_AND_GUILDS_CERTIFICATE: Education(EducationID.CITY_AND_GUILDS_CERTIFICATE, "city & guilds certificate"),
            EducationID.CITY_AND_GUILDS_CERTIFICATE_ADVANCED: Education(EducationID.CITY_AND_GUILDS_CERTIFICATE_ADVANCED, "city & guilds certificate - advanced"),
            EducationID.ONC: Education(EducationID.ONC, "ONC"),
            EducationID.CSE_GRADES_2_5: Education(EducationID.CSE_GRADES_2_5, "CSE grades 2-5"),
            EducationID.CSE_GRADE_1_GCE_O_LEVEL_GCSE_SCHOOL_CERTIFICATE: Education(EducationID.CSE_GRADE_1_GCE_O_LEVEL_GCSE_SCHOOL_CERTIFICATE, "CSE grade 1, GCE O level, GCSE, School Certificate"),
            EducationID.SCOTTISH_ORDINARY_LOWER_CERTIFICATE: Education(EducationID.SCOTTISH_ORDINARY_LOWER_CERTIFICATE, "Scottish Ordinary/ Lower Certificate"),
            EducationID.GCE_A_LEVEL_OR_HIGHER_CERTIFICATE: Education(EducationID.GCE_A_LEVEL_OR_HIGHER_CERTIFICATE, "GCE A level or Higher Certificate"),
            EducationID.SCOTTISH_HIGHER_CERTIFICATE: Education(EducationID.SCOTTISH_HIGHER_CERTIFICATE, "Scottish Higher Certificate"),
            EducationID.NURSING_QUALIFICATION: Education(EducationID.NURSING_QUALIFICATION, "Nursing qualification (e.g. SEN, SRN, SCM, RGN)"),
            EducationID.TEACHING_QUALIFICATION: Education(EducationID.TEACHING_QUALIFICATION, "Teaching qualification (not degree)"),
            EducationID.UNIVERSITY_DIPLOMA: Education(EducationID.UNIVERSITY_DIPLOMA, "University diploma"),
            EducationID.UNIVERSITY_OR_CNAA_FIRST_DEGREE: Education(EducationID.UNIVERSITY_OR_CNAA_FIRST_DEGREE, "University or CNAA first degree (e.g. BA, B.Sc, B.Ed)"),
            EducationID.UNIVERSITY_OR_CNAA_HIGHER_DEGREE: Education(EducationID.UNIVERSITY_OR_CNAA_HIGHER_DEGREE, "University or CNAA higher degree (e.g. M.Sc, Ph.D)"),
            EducationID.OTHER_TECHNICAL_PROFESSIONAL_OR_HIGHER_QUALIFICATION: Education(EducationID.OTHER_TECHNICAL_PROFESSIONAL_OR_HIGHER_QUALIFICATION, "Other technical, professional or higher qualification")
        }
        super().__init__(items)
    """
    def __init__(self):
        """
        Initialize the UKEducationMap object.
        """
        items: Dict[EducationID, Education] = {
            EducationID.UNKNOWN: Education(EducationID.UNKNOWN, "unknown"),
            EducationID.NO_FORMAL_QUALIFICATIONS: Education(EducationID.NO_FORMAL_QUALIFICATIONS, "no formal qualifications"),
            EducationID.YOUTH_TRAINING_CERTIFICATE: Education(EducationID.YOUTH_TRAINING_CERTIFICATE, "youth training certificate/skillseekers"),
            EducationID.RECOGNISED_TRADE_APPRENTICESHIP: Education(EducationID.RECOGNISED_TRADE_APPRENTICESHIP, "recognised trade apprenticeship completed"),
            EducationID.CLERICAL_AND_COMMERCIAL: Education(EducationID.CLERICAL_AND_COMMERCIAL, "clerical and commercial"),
            EducationID.CITY_AND_GUILDS_CERTIFICATE: Education(EducationID.CITY_AND_GUILDS_CERTIFICATE, "city & guilds certificate"),
            EducationID.CITY_AND_GUILDS_CERTIFICATE_ADVANCED: Education(EducationID.CITY_AND_GUILDS_CERTIFICATE_ADVANCED, "city & guilds certificate - advanced"),
            EducationID.ONC: Education(EducationID.ONC, "ONC"),
            EducationID.CSE_GRADES_2_5: Education(EducationID.CSE_GRADES_2_5, "CSE grades 2-5"),
            EducationID.CSE_GRADE_1_GCE_O_LEVEL_GCSE_SCHOOL_CERTIFICATE: Education(EducationID.CSE_GRADE_1_GCE_O_LEVEL_GCSE_SCHOOL_CERTIFICATE, "CSE grade 1, GCE O level, GCSE, School Certificate"),
            EducationID.SCOTTISH_ORDINARY_LOWER_CERTIFICATE: Education(EducationID.SCOTTISH_ORDINARY_LOWER_CERTIFICATE, "Scottish Ordinary/ Lower Certificate"),
            EducationID.GCE_A_LEVEL_OR_HIGHER_CERTIFICATE: Education(EducationID.GCE_A_LEVEL_OR_HIGHER_CERTIFICATE, "GCE A level or Higher Certificate"),
            EducationID.SCOTTISH_HIGHER_CERTIFICATE: Education(EducationID.SCOTTISH_HIGHER_CERTIFICATE, "Scottish Higher Certificate"),
            EducationID.NURSING_QUALIFICATION: Education(EducationID.NURSING_QUALIFICATION, "Nursing qualification (e.g. SEN, SRN, SCM, RGN)"),
            EducationID.TEACHING_QUALIFICATION: Education(EducationID.TEACHING_QUALIFICATION, "Teaching qualification (not degree)"),
            EducationID.UNIVERSITY_DIPLOMA: Education(EducationID.UNIVERSITY_DIPLOMA, "University diploma"),
            EducationID.UNIVERSITY_OR_CNAA_FIRST_DEGREE: Education(EducationID.UNIVERSITY_OR_CNAA_FIRST_DEGREE, "University or CNAA first degree (e.g. BA, B.Sc, B.Ed)"),
            EducationID.UNIVERSITY_OR_CNAA_HIGHER_DEGREE: Education(EducationID.UNIVERSITY_OR_CNAA_HIGHER_DEGREE, "University or CNAA higher degree (e.g. M.Sc, Ph.D)"),
            EducationID.OTHER_TECHNICAL_PROFESSIONAL_OR_HIGHER_QUALIFICATION: Education(EducationID.OTHER_TECHNICAL_PROFESSIONAL_OR_HIGHER_QUALIFICATION, "Other technical, professional or higher qualification")
        }
        super().__init__(items)