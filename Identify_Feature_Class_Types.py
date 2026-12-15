# Configure envionrment
import os
import sys
import arcpy
from arcgis.gis import GIS
from pathlib import Path
from zipfile import ZipFile

# Set workspace
arcpy.env.workspace = r""
out_folder_path = r""

# Connect to Portal
gis = GIS()

# Create empty list for all types of feature class
point_feature_classes = []
line_feature_classes = []
polygon_feature_classes = []
annotation_feature_class = []
dimension_feature_class = []
multipoint_feature_classes = []
multipatch_feature_classes = []
object3D_feature_classes = []

# New File Geodatabases' name based on the type of feature class
point_FGDB = "points.gdb"
line_FGDB = "lines.gdb"
polygon_FGDB = "polygons.gdb"
annotation_FGDB = "annotations.gdb"
dimension_FGDB = "dimensions.gdb"
multipoint_FGDB = "multipoints.gdb"
multipatch_FGDB = "multipatches.gdb"
object3D_FGDB = "objects3D.gdb"

# Set up a variable to count the number of feature classes
count = 0

# Search for the sample geodatabase shared with the organization
sample_FGDB = gis.content.search(
    query="title:Spys_Feature_Classes_gdb",
    item_type = "File Geodatabase",
    max_items = 5
    )

# Traverse the workspace(geodatabase)
walk = arcpy.da.Walk(datatype="FeatureClass")

# Categorize feature classes into corresponding lists
for dirpath, dirnames, filenames in walk:
    for filename in filenames:
        feature_class = os.path.join(dirpath, filename)
        desc = arcpy.Describe(feature_class)
        count += 1
        if desc.shapeType == "Polygon":
            polygon_feature_classes.append(feature_class)
        elif desc.shapeType == "Polyline":
            line_feature_classes.append(feature_class)
        elif desc.shapeType == "Point":
            point_feature_classes.append(feature_class)
        elif desc.shapeType == "Multipoint":
            multipoint_feature_classes.append(feature_class)
        elif desc.shapeType == "MultiPatch":
            multipatch_feature_classes.append(feature_class)    

if point_feature_classes:
    try:
        arcpy.management.CreateFileGDB(out_folder_path, point_FGDB)
        arcpy.conversion.FeatureClassToGeodatabase(point_feature_classes, os.path.join(out_folder_path, point_FGDB))

        arcpy.AddMessage("Create File Geodatabase completed successfully.")

    except arcpy.ExecuteError:
        arcpy.AddError("Create File Geodatabase failed.")
        arcpy.AddError(arcpy.GetMessages(2))

if line_feature_classes:
    arcpy.management.CreateFileGDB(out_folder_path, line_FGDB)
    arcpy.conversion.FeatureClassToGeodatabase(line_feature_classes, os.path.join(out_folder_path, line_FGDB))

if polygon_feature_classes:
    arcpy.management.CreateFileGDB(out_folder_path, polygon_FGDB)
    arcpy.conversion.FeatureClassToGeodatabase(polygon_feature_classes, os.path.join(out_folder_path, polygon_FGDB))

if multipoint_feature_classes:
    arcpy.management.CreateFileGDB(out_folder_path, multipoint_FGDB)
    arcpy.conversion.FeatureClassToGeodatabase(multipoint_feature_classes, os.path.join(out_folder_path, multipoint_FGDB))

if multipatch_feature_classes:
    arcpy.management.CreateFileGDB(out_folder_path, multipatch_FGDB)
    arcpy.conversion.FeatureClassToGeodatabase(multipatch_feature_classes, os.path.join(out_folder_path, multipatch_FGDB))