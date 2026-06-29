#!/usr/bin/env python3
"""
GitHub Topics Setter Script
Automatiza la configuración de topics en repositorios de GitHub.

Uso:
    python3 set_topics.py YOUR_GITHUB_TOKEN

Requisitos:
    pip install PyGithub
"""

import sys
from github import Github
from typing import Dict, List

# Mapeo de repositorios y sus topics
REPOSITORIES = {
    # Módulo 1 - HTML/CSS
    "ejercicios-modulo-1": ["adalab-bootcamp", "modulo-1", "html-css", "exercise"],
    "respositorio-carpetasordenadas": ["adalab-bootcamp", "modulo-1", "html-css", "exercise", "template"],
    "m1-evaluacion-intermedia-silviademiguel7": ["adalab-bootcamp", "modulo-1", "html-css", "pre-evaluation"],
    "m1-evaluacion-final-silviademiguel7": ["adalab-bootcamp", "modulo-1", "html-css", "final-evaluation"],
    "g-m1-divqueens": ["adalab-bootcamp", "modulo-1", "html-css", "project"],
    
    # Módulo 2 - JavaScript
    "gitPRmodulo2": ["adalab-bootcamp", "modulo-2", "javascript", "exercise", "git", "pull-requests"],
    "funcionesyparametros-desdecero": ["adalab-bootcamp", "modulo-2", "javascript", "exercise", "functions"],
    "m2-evaluacion-intermedia-silviademiguel7": ["adalab-bootcamp", "modulo-2", "javascript", "pre-evaluation"],
    "m2-evaluacion-final-silviademiguel7": ["adalab-bootcamp", "modulo-2", "javascript", "final-evaluation"],
    "proyectoModulo2": ["adalab-bootcamp", "modulo-2", "javascript", "project", "awesome-profile-cards"],
    "G_m2_Script-Tease": ["adalab-bootcamp", "modulo-2", "javascript", "project", "awesome-profile-cards"],
    
    # Módulo 3 - React
    "3.2ClasesDeES6": ["adalab-bootcamp", "modulo-3", "javascript", "exercise", "classes"],
    "3.3Intro-React": ["adalab-bootcamp", "modulo-3", "react", "exercise", "intro-react"],
    "m3-componentes-ejercicios": ["adalab-bootcamp", "modulo-3", "react", "exercise", "components"],
    "m3-eventos1-ejercicios": ["adalab-bootcamp", "modulo-3", "react", "exercise", "events"],
    "m3-react-lesson-7": ["adalab-bootcamp", "modulo-3", "react", "exercise"],
    "m3-ejerFindeTutoria": ["adalab-bootcamp", "modulo-3", "react", "exercise"],
    "modulo3-react2": ["adalab-bootcamp", "modulo-3", "react", "exercise"],
    "m3-evaluacion-intermedia-silviademiguel7": ["adalab-bootcamp", "modulo-3", "react", "pre-evaluation"],
    "m3-evaluacion-final-silviademiguel7": ["adalab-bootcamp", "modulo-3", "react", "final-evaluation"],
    "filtro-por-genero": ["adalab-bootcamp", "modulo-3", "react", "exercise"],
    "g-m3-splice-girls": ["adalab-bootcamp", "modulo-3", "react", "project"],
}

def set_topics(username: str, token: str) -> None:
    """
    Configura los topics en los repositorios especificados.
    
    Args:
        username: Nombre de usuario de GitHub
        token: Personal Access Token de GitHub
    """
    
    try:
        # Autenticarse con GitHub
        g = Github(token)
        user = g.get_user()
        
        print(f"✅ Conectado como: {user.login}\n")
        print(f"📝 Configurando topics en {len(REPOSITORIES)} repositorios...\n")
        
        success_count = 0
        error_count = 0
        
        for repo_name, topics in REPOSITORIES.items():
            try:
                repo = user.get_repo(repo_name)
                
                # Establecer topics
                repo.edit(topics=topics)
                
                print(f"✅ {repo_name}")
                print(f"   Topics: {', '.join(topics)}\n")
                success_count += 1
                
            except Exception as e:
                print(f"❌ {repo_name}")
                print(f"   Error: {str(e)}\n")
                error_count += 1
        
        # Resumen
        print("\n" + "="*60)
        print(f"✅ Completado: {success_count} repositorios")
        print(f"❌ Errores: {error_count} repositorios")
        print("="*60)
        
    except Exception as e:
        print(f"❌ Error de autenticación: {str(e)}")
        print("\nVerifica que el token sea válido y tenga los permisos necesarios.")
        sys.exit(1)

def main():
    """Función principal."""
    
    if len(sys.argv) < 2:
        print("❌ Uso: python3 set_topics.py YOUR_GITHUB_TOKEN")
        print("\n📝 Pasos para obtener tu token:")
        print("1. Ve a https://github.com/settings/tokens")
        print("2. Haz clic en 'Generate new token (classic)'")
        print("3. Selecciona el scope 'repo' (Full control of private repositories)")
        print("4. Copia el token y úsalo como argumento\n")
        sys.exit(1)
    
    token = sys.argv[1]
    
    # Obtener usuario (si se proporciona como segundo argumento)
    username = sys.argv[2] if len(sys.argv) > 2 else None
    
    set_topics(username or "silviademiguel7", token)

if __name__ == "__main__":
    main()
