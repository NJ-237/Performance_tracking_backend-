from django.db import models
from django.contrib.auth.models import User
from django.contrib.auth.models import AbstractUser
from django.conf import settings;'l[]'



from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver
from rest_framework.authtoken.models import Token



@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_auth_token(sender, instance=None, created=False, **kwargs):
    if created:
        Token.objects.create(user=instance)

    for user in User.objects.all():
       Token.objects.get_or_create(user=user)    

class Profile(models.Model):
    # user = models.OneToOneField( User,
    #     # settings.AUTH_USER_MODEL, 
    #     on_delete=models.CASCADE,
    #     # primary_key=True, 
    #     related_name='profile')
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile', primary_key=True)
    phone_number = models.IntegerField(null=True)
    service_location = models.TextField(max_length=100,null=True )
    role = models.TextField(max_length=100,null=True )
    employee_id = models.CharField(max_length=100,null=True )
    gender = models.TextField(max_length=10,null=True)

    
    def __str__(self):
        return f"{self.user.username}"

# class User(AbstractUser):
#         manager = models.ForeignKey(SomeModel, on_delete=models.CASCADE, related_name='managed_users', null=True, blank=True)

#         role = models.CharField(max_length=50, blank=True, null=True)  # Example
    
# Create your models here.

# active_users = User.objects.filter(is_active=True)

# for user in active_users:
#     user.status = "active"  # Modify the object
#     user.save()  # Save the changes to the database


# models.py input data from ReportSide 

class Shift(models.Model):
    SHIFT_CHOICES = [
        (1, 'Shift 1 (6:00 AM - 2:00 PM)'),
        (2, 'Shift 2 (2:00 PM - 10:00 PM)'),
        (3, 'Shift 3 (10:00 PM - 6:00 AM)'),
    ]
    date = models.DateField()
    shift_number = models.IntegerField(choices=SHIFT_CHOICES)
    # CRO = models.ForeignKey(Profile, on_delete=models.CASCADE)
    # CDQ = models.ForeignKey(Profile, on_delete=models.CASCADE)
    # Patroller = models.ForeignKey(Profile, on_delete=models.CASCADE)

     # Operator fields
    CRO1 = models.ForeignKey(Profile, on_delete=models.SET_NULL, null=True, related_name='cro1_shifts')
    CRO2 = models.ForeignKey(Profile, on_delete=models.SET_NULL, null=True, related_name='cro2_shifts')
    Patroller1 = models.ForeignKey(Profile, on_delete=models.SET_NULL, null=True, related_name='patroller1_shifts')
    Patroller2 = models.ForeignKey(Profile, on_delete=models.SET_NULL, null=True, related_name='patroller2_shifts')
    CDQ = models.ForeignKey(Profile, on_delete=models.SET_NULL, null=True, related_name='cdq_shifts')
    
    # Other personnel that may not be in Profile
    APP_ELEC = models.CharField(max_length=100)
    APP_MECA = models.CharField(max_length=100)
    Laboratin1 = models.CharField(max_length=100)
    Laboratin2 = models.CharField(max_length=100)

    # Metadata
    created_by = models.ForeignKey(Profile, on_delete=models.SET_NULL, null=True, related_name='created_shifts')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="updated_shifts")
   

    #   # Extraction silo data (as JSON)
    # extraction_silo = models.JSONField(default=dict)
    # ensilage_silo = models.JSONField(default=dict)
    
    class Meta:
        unique_together = ('date', 'shift_number')
        ordering = ['date', 'shift_number']


class Equipement(models.Model):
    BROYEUR_CHOICES = [
        ('BROYEUR-1', 'Broyeur 1'),
        ('BROYEUR-4', 'Broyeur 4'),
        ('BROYEUR-5', 'Broyeur 5'),
    ]
    # shift = models.ForeignKey(Shift, on_delete=models.CASCADE, related_name='Mill_productiont')

    equipement_id = models.IntegerField( primary_key=True)
    # port_id = models.AutoField(max_length=10, primary_key=True)
    BDP = models.IntegerField()
    Name = models.CharField(max_length=50)
    capacity = models.IntegerField()
    longueur = models.IntegerField()
    largeur = models.IntegerField()
    Date_de_fabrication = models.DateField()
    Date_installation = models.DateField()
    
class Ciment_type(models.Model):
     ciment_id = models.AutoField( primary_key=True)
     name = models.CharField(max_length=50)
     ciment_speciaux = models.CharField(max_length=50)
        
   
class Mill_production(models.Model):
    shift = models.ForeignKey(Shift, on_delete=models.CASCADE, related_name='Mill_productiont')
    # equipement_id = models.ForeignKey(Equipement, on_delete=models.CASCADE, related_name='Mill_productiont')
    production = models.IntegerField()
    # ciment_id = models.ForeignKey(Ciment_type, on_delete=models.CASCADE, related_name='Mill_productiont')
    user = models.ForeignKey(Profile, null=True, blank=True, on_delete=models.CASCADE)

      # Common fields for all broyeurs
    clinker_debut = models.FloatField()
    clinker_fin = models.FloatField()
    clinker_Difference = models.FloatField(null=True, blank=True)
    pouzzolane_debut = models.FloatField()
    pouzzolane_fin = models.FloatField()
    pouzzolane_Difference = models.FloatField(null=True, blank=True)
    gypse_debut = models.FloatField()
    gypse_fin = models.FloatField()
    gypse_Difference = models.FloatField(null=True, blank=True)
    fine_debut = models.FloatField()
    fine_fin = models.FloatField()
    fine_Difference = models.FloatField(null=True, blank=True)
    compteur_horaire_debut = models.FloatField()
    compteur_horaire_fin = models.FloatField()
    compteur_horaire_Difference = models.FloatField(null=True, blank=True)
    SO3 = models.FloatField()
    Blaines = models.FloatField()
    commentaires = models.TextField(blank=True)
    ensilage_silo = models.CharField(default=dict, max_length=10)
    # Situation
    extraction_silo = models.CharField(default=dict,max_length=10)
    no_godets_receptions = models.FloatField(null=True, blank=True)
    arret_par_incident = models.FloatField(null=True, blank=True)
    HNA = models.FloatField(null=True, blank=True)
    Ecart_type = models.FloatField(null=True, blank=True)
    temp = models.FloatField(null=True, blank=True)
    

# class DailyKPIResult(models.Model):
#     # Field to track the period/date the KPI relates to
#     # For simplicity, we'll use a single date, but you might need start_date/end_date
#     kpi_date = models.DateField(unique=True) 
    
#     # Store the calculated KPI values
#     arret_par_incident = models.FloatField()
#     PRI = models.FloatField()
#     total_production_kpi = models.FloatField() # Renamed to avoid confusion with raw production sum
#     HNA = models.FloatField()
#     Ecart_type = models.FloatField()
#     total_optimisation = models.FloatField()
#     Blaines = models.FloatField()
#     temp = models.FloatField()
#     total_qualites = models.FloatField()
    
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"KPIs for {self.kpi_date}"

  
class Port_production(models.Model):
    shift = models.ForeignKey(Shift, on_delete=models.CASCADE, related_name='Port_production')
    commentaires = models.TextField(blank=True)
    debut = models.DateTimeField(null=True, blank=True)
    fin = models.DateTimeField(null=True, blank=True)
    duree = models.DurationField(null=True, blank=True)
    compteur_debut = models.FloatField(null=True, blank=True)
    compteur_fin = models.FloatField(null=True, blank=True)
    dechargement = models.FloatField(null=True, blank=True)
    ensilage_silo = models.CharField(default=dict, max_length=10)
    situation_entree_quart = models.CharField(max_length=20, null=True, blank=True, choices=[
        ('En Marche', 'En Marche'),
        ('En Arret', 'En Arret')
    ])


class Dryer_production(models.Model):
    shift = models.ForeignKey(Shift, on_delete=models.CASCADE, related_name='Dryer_production')
       # Matieres premieres pour secheur 
    PZ_humide_debut = models.FloatField()
    PZ_humide_fin = models.FloatField()
    PZ_humide_Difference = models.FloatField()
    # PZ_humide_Production = models.FloatField()
    bande_melange_debut = models.FloatField()
    bande_melange_fin = models.FloatField()
    bande_melange_Difference = models.FloatField()
    # bande_melange_Production = models.FloatField()
    compteur_horaire_debut = models.FloatField()
    compteur_horaire_fin = models.FloatField()
    compteur_horaire_Difference = models.FloatField()
    # compteur_horaire_Production = models.FloatField()
    quality = models.CharField(max_length=100, blank=True)
    production = models.FloatField(max_length=100, blank=True)
    commentaires = models.TextField(blank=True)
    humidites_entree = models.FloatField(blank=True)
    humidites_sortie = models.FloatField(blank=True)

    # broyeur_type = models.CharField(max_length=10, choices=BROYEUR_CHOICES)
    
    # Godets data
    nbre_godets = models.IntegerField()
    poids_godets = models.FloatField()
    debit = models.FloatField()
    

    situation_entree_quart = models.CharField(max_length=20, null=True, blank=True, choices=[
        ('En Marche', 'En Marche'),
        ('En Arret', 'En Arret')
    ])
    ensilage_silo = models.CharField(default=dict,max_length=10)


class ExpeditionData(models.Model):
    # expedition_id = models.AutoField(max_length=10, primary_key=True)
    shift = models.ForeignKey(Shift, on_delete=models.CASCADE, related_name='expedition_data')
    
    # Expedition data
    kk_chargee_nomayos_kk = models.TextField()
    kk_chargee_nomayos_NbreCamion = models.FloatField()
    kk_chargee_nomayos_Tonnage = models.FloatField()
    gypse_chargee_nomayos_kk = models.FloatField()
    gypse_chargee_nomayos_NbreCamion = models.FloatField()
    gypse_chargee_nomayos_Tonnage = models.FloatField()
    gypse_figuil_kk = models.FloatField()
    gypse_figuil_NbreCamion = models.FloatField()
    gypse_figuil_Tonnage = models.FloatField()
    petcoke_figuil_kk = models.FloatField()
    petcoke_figuil_NbreCamion = models.FloatField()
    petcoke_figuil_Tonnage = models.FloatField()
    kk_cimaf_kk = models.FloatField()
    kk_cimaf_NbreCamion = models.FloatField()
    kk_cimaf_Tonnage = models.FloatField()
    kk_dangote_kk = models.FloatField()
    kk_dangote_NbreCamion = models.FloatField()
    kk_dangote_Tonnage = models.FloatField()
    kk_miraco_kk = models.FloatField()
    kk_miraco_NbreCamion = models.FloatField()
    kk_miraco_Tonnage = models.FloatField()
    
    # Reception camions
    reception_camions_rejets = models.FloatField()
    provenance_lieu = models.CharField(max_length=100)
    nbre_camion = models.IntegerField()
    tonnage = models.FloatField()
    
    # Stock biomasse
    no_godets_cim_biomasse = models.IntegerField()
    godets_geocycle_biomasse = models.IntegerField()
    no_godets_receptions = models.IntegerField()
    tonnage_stock_receptions = models.FloatField()


class Feedback(models.Model):
    user = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='feedbacks')
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('acknowledged', 'Acknowledged'),
        ('resolved', 'Resolved'),
    ]
    
    title = models.CharField(max_length=200)
    message = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='pending')
    response = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title

class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    feedback = models.ForeignKey(Feedback, on_delete=models.CASCADE)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Notification for {self.user.username}"



class Performance(models.Model):
    shift = models.ForeignKey(Shift, on_delete=models.CASCADE, related_name='Performance')
    stability = models.IntegerField(null=True, blank=True)
    optimization = models.IntegerField(null=True, blank=True)
    environment = models.IntegerField(null=True, blank=True)
    production = models.IntegerField(null=True, blank=True)
