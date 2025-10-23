from enum import Enum

class Sidebar:
    sidebar_items = {
        "Dashboard Overview": {
            "icon": "fas fa-chart-pie",
            "sub_items": {
                "Operational Dashboard": {
                    "icon": "fas fa-tachometer-alt", 
                    "url": "/dashboard/operational/", 
                    "groups": ["Admin", "CEO", "Director", "Management"]
                },
                "Asset Health Dashboard": {
                    "icon": "fas fa-heartbeat", 
                    "url": "/dashboard/asset-health/", 
                    "groups": ["Admin", "CEO", "Director", "Engineering Team", "Maintenance Team"]
                },
                "Inspection Analytics": {
                    "icon": "fas fa-chart-line", 
                    "url": "/dashboard/inspection-analytics/", 
                    "groups": ["Admin", "CEO", "Director", "GIS Team", "Planning Team"]
                },
                "Predictive Maintenance": {
                    "icon": "fas fa-robot", 
                    "url": "/dashboard/predictive-maintenance/", 
                    "groups": ["Admin", "CEO", "Director", "Engineering Team"]
                },
            },
        },
        
        "Trans. Line Management": {
            "icon": "fas fa-bolt",
            "sub_items": {
                "Tower Inventory": {
                    "icon": "fas fa-map-marker-alt", 
                    "url": "/transmission/towers/", 
                    "groups": ["Admin", "Engineering Team", "Maintenance Team", "GIS Team"]
                },
                "Defect Management": {
                    "icon": "fas fa-exclamation-triangle", 
                    "url": "/transmission/defects/",
                    "groups": ["Admin", "Engineering Team", "Maintenance Team", "Field Inspectors"]
                },
                "Inspection Records": {
                    "icon": "fas fa-clipboard-check", 
                    "url": "/transmission/inspections/",
                    "groups": ["Admin", "Engineering Team", "Maintenance Team", "Field Inspectors", "Drone Teams"]
                },
                "Maintenance Logs": {
                    "icon": "fas fa-tools", 
                    "url": "/transmission/maintenance/",
                    "groups": ["Admin", "Engineering Team", "Maintenance Team"]
                },
                "Comparative Analysis": {
                    "icon": "fas fa-columns", 
                    "url": "/transmission/comparison/",
                    "groups": ["Admin", "CEO", "Director", "Engineering Team", "GIS Team"]
                },
                "Transmission Reports": {
                    "icon": "fas fa-file-alt", 
                    "groups": ["Admin", "CEO", "Director", "Engineering Team", "Management"],
                    "sub_items": {
                        "Defect Analysis": {
                            "icon": "fas fa-chart-pie", 
                            "url": "/transmission/reports/defects/",
                            "groups": ["Admin", "CEO", "Director", "Engineering Team"]
                        },
                        "Maintenance Reports": {
                            "icon": "fas fa-wrench", 
                            "url": "/transmission/reports/maintenance/",
                            "groups": ["Admin", "CEO", "Director", "Engineering Team"]
                        },
                        "Performance Trends": {
                            "icon": "fas fa-chart-line", 
                            "url": "/transmission/reports/trends/",
                            "groups": ["Admin", "CEO", "Director", "Engineering Team"]
                        },
                    }
                },
            }
        },

        "Substation Management": {
            "icon": "fas fa-industry",
            "sub_items": {
                "Substation Inventory": {
                    "icon": "fas fa-th-large", 
                    "url": "/substation/inventory/",
                    "groups": ["Admin", "Engineering Team", "Planning Team", "GIS Team"]
                },
                "Layout Verification": {
                    "icon": "fas fa-drafting-compass", 
                    "url": "/substation/layout-verification/",
                    "groups": ["Admin", "Engineering Team", "Planning Team"]
                },
                "As-Built Comparison": {
                    "icon": "fas fa-layer-group", 
                    "url": "/substation/as-built/",
                    "groups": ["Admin", "Engineering Team", "Planning Team", "GIS Team"]
                },
                "Historical Archives": {
                    "icon": "fas fa-archive", 
                    "url": "/substation/history/",
                    "groups": ["Admin", "Engineering Team", "Planning Team", "Management"]
                },
                "Substation Reports": {
                    "icon": "fas fa-file-contract", 
                    "groups": ["Admin", "CEO", "Director", "Engineering Team"],
                    "sub_items": {
                        "Layout Deviation": {
                            "icon": "fas fa-exclamation-circle", 
                            "url": "/substation/reports/deviations/",
                            "groups": ["Admin", "Engineering Team", "Planning Team"]
                        },
                        "Maintenance History": {
                            "icon": "fas fa-history", 
                            "url": "/substation/reports/maintenance/",
                            "groups": ["Admin", "Engineering Team", "Management"]
                        },
                    }
                },
            }
        },
        
        "Right-of-Way Management": {
            "icon": "fas fa-road",
            "sub_items": {
                "Corridor Mapping": {
                    "icon": "fas fa-map", 
                    "url": "/row/corridor-mapping/",
                    "groups": ["Admin", "GIS Team", "Planning Team", "Management"]
                },
                "Vegetation Analysis": {
                    "icon": "fas fa-tree", 
                    "url": "/row/vegetation/",
                    "groups": ["Admin", "GIS Team", "Planning Team", "Maintenance Team"]
                },
                "Encroachment Detection": {
                    "icon": "fas fa-building", 
                    "url": "/row/encroachment/",
                    "groups": ["Admin", "GIS Team", "Planning Team", "Legal Team"]
                },
                "Clearance Verification": {
                    "icon": "fas fa-ruler-combined", 
                    "url": "/row/clearance/",
                    "groups": ["Admin", "GIS Team", "Planning Team", "Maintenance Team"]
                },
                "ROW Reports": {
                    "icon": "fas fa-chart-bar", 
                    "groups": ["Admin", "CEO", "Director", "Planning Team"],
                    "sub_items": {
                        "Encroachment Trends": {
                            "icon": "fas fa-chart-line", 
                            "url": "/row/reports/encroachment-trends/",
                            "groups": ["Admin", "Planning Team", "Management"]
                        },
                        "Vegetation Management": {
                            "icon": "fas fa-leaf", 
                            "url": "/row/reports/vegetation/",
                            "groups": ["Admin", "Maintenance Team", "Planning Team"]
                        },
                    }
                },
            }
        },
        
        "Drone Operations": {
            "icon": "fas fa-satellite-dish",
            "sub_items": {
                "Flight Planning": {
                    "icon": "fas fa-route", 
                    "url": "/drone/flight-planning/",
                    "groups": ["Admin", "Drone Teams", "GIS Team"]
                },
                "Mission Management": {
                    "icon": "fas fa-tasks", 
                    "url": "/drone/missions/",
                    "groups": ["Admin", "Drone Teams", "Field Inspectors"]
                },
                "Data Upload": {
                    "icon": "fas fa-cloud-upload-alt", 
                    "url": "/drone/data-upload/",
                    "groups": ["Admin", "Drone Teams", "Field Inspectors"]
                },
                "Image Gallery": {
                    "icon": "fas fa-images", 
                    "url": "/drone/gallery/",
                    "groups": ["Admin", "Drone Teams", "Field Inspectors", "Engineering Team"]
                },
                "Video Library": {
                    "icon": "fas fa-video", 
                    "url": "/drone/videos/",
                    "groups": ["Admin", "Drone Teams", "Field Inspectors", "Engineering Team"]
                },
            }
        },
        
        "Asset Documentation": {
            "icon": "fas fa-folder-open",
            "sub_items": {
                "Document Repository": {
                    "icon": "fas fa-database", 
                    "url": "/documents/repository/",
                    "groups": ["Admin", "Engineering Team", "GIS Team", "Planning Team"]
                },
                "Inspection Reports": {
                    "icon": "fas fa-file-medical", 
                    "url": "/documents/inspections/",
                    "groups": ["Admin", "Engineering Team", "Maintenance Team", "Field Inspectors"]
                },
                "Maintenance Records": {
                    "icon": "fas fa-clipboard-list", 
                    "url": "/documents/maintenance/",
                    "groups": ["Admin", "Engineering Team", "Maintenance Team"]
                },
                "Historical Archives": {
                    "icon": "fas fa-archive", 
                    "url": "/documents/history/",
                    "groups": ["Admin", "Engineering Team", "Planning Team", "Management"]
                },
            }
        },

        "Spatial Analysis": {
            "icon": "fas fa-globe-africa",
            "sub_items": {
                "GIS Mapping": {
                    "icon": "fas fa-map-marked-alt", 
                    "url": "/spatial/mapping/",
                    "groups": ["Admin", "GIS Team", "Planning Team", "Engineering Team"]
                },
                "Heat Map Analysis": {
                    "icon": "fas fa-fire", 
                    "url": "/spatial/heatmaps/",
                    "groups": ["Admin", "GIS Team", "Planning Team", "Management"]
                },
                "Thematic Mapping": {
                    "icon": "fas fa-palette", 
                    "url": "/spatial/thematic/",
                    "groups": ["Admin", "GIS Team", "Planning Team"]
                },
                "3D Visualization": {
                    "icon": "fas fa-cube", 
                    "url": "/spatial/3d-visualization/",
                    "groups": ["Admin", "GIS Team", "Engineering Team", "Management"]
                },
                "Measurement Tools": {
                    "icon": "fas fa-ruler", 
                    "url": "/spatial/measurement/",
                    "groups": ["Admin", "GIS Team", "Planning Team", "CEO", "Director"]
                },
            }
        },
        
        "Analytics & Reporting": {
            "icon": "fas fa-chart-bar",
            "sub_items": {
                "Defect Analytics": {
                    "icon": "fas fa-exclamation-circle", 
                    "url": "/analytics/defects/",
                    "groups": ["Admin", "CEO", "Director", "Engineering Team", "Management"]
                },
                "Performance Metrics": {
                    "icon": "fas fa-chart-line", 
                    "url": "/analytics/performance/",
                    "groups": ["Admin", "CEO", "Director", "Engineering Team"]
                },
                "Predictive Analytics": {
                    "icon": "fas fa-brain", 
                    "url": "/analytics/predictive/",
                    "groups": ["Admin", "CEO", "Director", "Engineering Team"]
                },
                "Trend Analysis": {
                    "icon": "fas fa-chart-area", 
                    "url": "/analytics/trends/",
                    "groups": ["Admin", "CEO", "Director", "Planning Team"]
                },
                "Automated Reports": {
                    "icon": "fas fa-file-export", 
                    "url": "/analytics/automated-reports/",
                    "groups": ["Admin", "CEO", "Director", "Management"]
                },
            }
        },
        
        "User Management": {
            "icon": "fas fa-users-cog",
            "sub_items": {
                "User Accounts": {
                    "icon": "fas fa-user-friends", 
                    "url": "/users/accounts/", 
                    "groups": ["Admin", "Director"]
                },
                "Role Management": {
                    "icon": "fas fa-user-tag", 
                    "url": "/users/roles/", 
                    "groups": ["Admin"]
                },
                "Team Management": {
                    "icon": "fas fa-users", 
                    "url": "/users/teams/", 
                    "groups": ["Admin", "Director"]
                },
                "Access Logs": {
                    "icon": "fas fa-history", 
                    "url": "/users/access-logs/", 
                    "groups": ["Admin"]
                },
            },
        },
        
        "System Administration": {
            "icon": "fas fa-cogs",
            "sub_items": {
                "System Configuration": {
                    "icon": "fas fa-sliders-h", 
                    "url": "/admin/system/", 
                    "groups": ["Admin"]
                },
                "Notification Settings": {
                    "icon": "fas fa-bell", 
                    "url": "/admin/notifications/", 
                    "groups": ["Admin", "Director"]
                },
                "Data Management": {
                    "icon": "fas fa-database", 
                    "url": "/admin/data/", 
                    "groups": ["Admin"]
                },
                "Backup & Recovery": {
                    "icon": "fas fa-hdd", 
                    "url": "/admin/backup/", 
                    "groups": ["Admin"]
                },
            },
        },
        
        "Admin Panel": {
            "icon": "fas fa-user-shield",
            "url": "/admin/",
            "groups": ["Admin"]
        }
    }