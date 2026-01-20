'''
Projet de Ismael KOUBAA MI14
'''
import csv
from PIL import Image, ImageDraw
from math import sqrt




def moyennes_couleurs(image : Image,top_left : tuple[int], bottom_right : tuple[int]):
    """
    Prend en paramètre une image convertit en rgb et renvoie le code rgb de la moyenne de chaque
    pixel
    Précondition : 
    Exemple(s) :
    $$$ 
    """
    x = bottom_right[0]-top_left[0]
    y = bottom_right[1]-top_left[1]
    image_rgb = image.convert('RGB')
    moy=[0,0,0]    
    for i in range(top_left[0],bottom_right[0]):
        for j in range(top_left[1],bottom_right[1]):
            pixel_actuel = image_rgb.getpixel((i,j)) 
            moy[0]+=  pixel_actuel[0]      # Rouge
            moy[1]+=  pixel_actuel[1]      #vert
            moy[2]+=  pixel_actuel[2]      #bleu
    n=(x*y)
    return (moy[0]//n,moy[1]//n,moy[2]//n)

def couleur_proche(couleur1 : tuple[int],couleur2 : tuple[int]):
    """Renvoie True si les 2 couleurs placé en paramètre sont proche et False sinon

    Précondition : 
    Exemple(s) :
    $$$ couleur_proche([10,10,10],[9,5,2])
    True
    """
    r1,r2 = couleur1[0],couleur2[0]
    v1,v2 = couleur1[1],couleur2[1]
    b1,b2 = couleur1[2],couleur2[2]
    seuil = 10
    return  sqrt( (r1-r2)**2 + (v1-v2)**2 + (b1-b2)**2) <= seuil

    

class Bloc:
    """
    Création de la class Bloc pour l'utiliser dans la découpe d'image
    """
    def __init__( self,  top_left : tuple[int] , bottom_right :tuple[int], image = None, sous_bloc = None,couleur = None):
        """Constructeur d'un bloc
        Exemple(s) :
        $$$ 

        """
        self.top_left=top_left
        self.bottom_right=bottom_right
        self.image = image
        if image != None:
             self.couleur_moy = moyennes_couleurs(image,top_left,bottom_right)
        self.sous_bloc = sous_bloc
        self.couleur = couleur
        
    def __repr__(self):
        """affichage d'une bloc dans l'interpréteur

        Précondition : 
        Exemple(s) :
        $$$ 

        """
        if self.sous_bloc is None:
            return f'Bloc({self.top_left},{self.bottom_right},{self.couleur_moy})'
        else:
            return f'Bloc({self.top_left},{self.bottom_right},{self.sous_bloc})'
    
    def uniform(self):
        """Renvoie True si un bloc est uniform et False sinon
        Précondition : 
        Exemple(s) :
        $$$ 
        """
        sous_bloc = diviseur_de_bloc(self)
        couleur = []
        for i in range(4):
            couleur.append(sous_bloc[i].couleur_moy)
        comp1 = couleur_proche(couleur[0],couleur[1]) and couleur_proche(couleur[2],couleur[3])
        comp2 = couleur_proche(couleur[0],couleur[2]) and couleur_proche(couleur[1],couleur[3])
        comp3 = couleur_proche(couleur[0],couleur[3]) and couleur_proche(couleur[1],couleur[2])
        return comp1 and comp2 and comp3
        


def diviseur_de_bloc(bloc : Bloc):
    """Découpe un bloc en 4 sous bloc et renvoie un liste contenant ces blocs

    Précondition : 
    Exemple(s) :
    $$$ im = Image.open('calbuth.png')
    $$$ image = Bloc((0,0),(256,256),im)
    $$$ diviseur_de_bloc(im)
    [Bloc((0, 0),(128, 128)), Bloc((128, 0),(256, 128)), Bloc((0, 129),(129, 256)), Bloc((129, 129),(256, 256))]
    """
    a,b = bloc.top_left
    c,d = bloc.bottom_right
    x = (a + c) // 2
    y = (b + d) // 2
    bloc_top_left = Bloc((a, b), (x, y), bloc.image)
    bloc_top_right = Bloc((x, b), (c, y), bloc.image)
    bloc_bottom_left = Bloc((a, y), (x, d), bloc.image)
    bloc_bottom_right = Bloc((x, y), (c, d), bloc.image)
    return [bloc_top_left, bloc_top_right, bloc_bottom_left, bloc_bottom_right]

def couleur_four_bloc(bloc_pere : Bloc):
    """Renvoie la couleur moyenne des 4 sous_blocs d'un bloc

    Précondition : 
    Exemple(s) :
    $$$ im = Image.open('calbuth.png')
    $$$ image = Bloc((0,0),(256,256),im)
    $$$ d = diviseur_de_bloc(image)
    $$$ couleur_four_bloc(d[1])
    >>>[179, 157, 96]
    
    """
    sous_bloc = diviseur_de_bloc(bloc_pere)
    couleur = [0,0,0]
    for i in range(4):
        couleur[0]+=sous_bloc[i].couleur_moy[0]
        couleur[1]+=sous_bloc[i].couleur_moy[1]
        couleur[2]+=sous_bloc[i].couleur_moy[2]
    couleur[0]//=4
    couleur[1]//=4
    couleur[2]//=4
    return couleur
    

def decoupe_image(image: Bloc, ordre: int):
    """Decoupe une image en sous blocs.

    Preconditions:
        - ordre: un entier positif
    """
    if ordre != 0:
        all_sous_bloc = diviseur_de_bloc(image)
        sb1 = decoupe_image(all_sous_bloc[0], ordre - 1)
        sb2 = decoupe_image(all_sous_bloc[1], ordre - 1)
        sb3 = decoupe_image(all_sous_bloc[2], ordre - 1)
        sb4 = decoupe_image(all_sous_bloc[3], ordre - 1)
        if image.uniform():
            return Bloc(image.top_left, image.bottom_right, image.image)
        else:
            return Bloc(image.top_left, image.bottom_right, image.image, [sb1, sb2, sb3, sb4])
    else:
        couleur_moyenne = moyennes_couleurs(image.image, image.top_left, image.bottom_right)
        return Bloc(image.top_left, image.bottom_right, image.image)

    
    
def draw_block(draw,bloc):
    """Dessine récursivement les sous bloc

    Preconditions:
        - draw: le dessin de l'image qu'on souhaite afficher
        - bloc: Le bloc de départ
    """
    if bloc.sous_bloc is None:
        draw.rectangle((bloc.top_left, bloc.bottom_right), fill=bloc.couleur_moy)
    else:
        for sub_bloc in bloc.sous_bloc:
            draw_block(draw, sub_bloc)
    
def affiche(nom_im : str ,ordre : int):
    """
    Affiche l'image de nom nom_im à l'ordre ordre 
    Préconditions:
            - nom_im : est le nom d'une image qui existe
            - ordre est un entier naturel
    """
    im = Image.open(nom_im)
    im_rgb = im.convert('RGB')
    image = Bloc((0,0),(im.size),im_rgb)
    draw = ImageDraw.Draw(im_rgb)
    bloc_pere = decoupe_image(image,ordre)
    draw_block(draw,bloc_pere)
    im_rgb.show()

def write_in_file(bloc : Bloc ,  file):
    """Ecrit dans un fichier csv file chaque block permettant de dessiner l'image
    """
    if bloc.sous_bloc is None:
        top1,top2 = bloc.top_left
        bottom1,bottom2 = bloc.bottom_right
        coul1,coul2,coul3=bloc.couleur_moy
        file.write(f"{top1},{top2},{bottom1},{bottom2},{coul1},{coul2},{coul3}\n")
    else:
        for sub_bloc in bloc.sous_bloc:
            write_in_file(sub_bloc,file)

def save_csv(nom_im : str , ordre : int):
    """Créer et enregister l'image dans un fichier csv
    """
    file = open(nom_im[:-4] +'.csv','w')
    im = Image.open(nom_im)
    im_rgb = im.convert('RGB')
    image = Bloc((0,0),(im.size),im_rgb)
    bloc_pere = decoupe_image(image,ordre)
    write_in_file(bloc_pere,file)
    file.close()
    
def read_csv(nom_csv : str):
    """
    Renvoie l'image contenu dans un fichier cvs
    """
    file = open(nom_csv,'r')
    all_lines = file.readlines()
    all_blocs=[]
    maxiy = 0
    maxix = 0
    for i in range(len(all_lines)):
        line = all_lines[i].split(",")
        if len(line)==7:
            for i in range(7):
                line[i]= int(line[i])
            if line[2]>maxiy:
                  maxiy = line[2]
            if line[3]>maxix:
                  maxix = line[3]
            top_left = (line[0],line[1])
            bottom_right = (line[2],line[3])
            couleur = (line[4],line[5],line[6])
            bloc_line = Bloc(top_left,bottom_right,None,None,couleur)
            all_blocs.append(bloc_line)
    im_rgb = Image.new("RGB",(maxiy,maxix))
    draw = ImageDraw.Draw(im_rgb)
    for elt in all_blocs:
        elt.image = im_rgb
        draw.rectangle((elt.top_left, elt.bottom_right),fill=elt.couleur)
    im_rgb.show()

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 3:
        print("Il n'y a pas assez de parametre")
    else:
        nom_im,ordre = sys.argv[1:]
        ordre = int(ordre)
        affiche(nom_im,ordre)
