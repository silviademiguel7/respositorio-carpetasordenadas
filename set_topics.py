#!/usr/bin/env python3
"""
GitHub Topics Setter Script (SSH Version)
Automatiza la configuración de topics en repositorios de GitHub usando SSH.

Uso:
    python3 set_topics.py

Requisitos:
    pip install PyGithub
    SSH key configurada en GitHub (~/.ssh/id_rsa o similar)
"""

import sys
import os
from github import Github
from github import GithubException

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

def set_topics_with_ssh() -> None:
    """
    Configura los topics en los repositorios especificados usando SSH.
    PyGithub usa automáticamente SSH si está configurado y no se proporciona token.
    """
    
    try:
        # Autenticarse con GitHub usando SSH (sin parámetros)
        g = Github()
        user = g.get_user()
        
        print(f"✅ Conectado como: {user.login}\n")
        print(f"📝 Configurando topics en {len(REPOSITORIES)} repositorios...\n")
        print("="*60)
        
        success_count = 0
        error_count = 0
        failed_repos = []
        
        for repo_name, topics in REPOSITORIES.items():
            try:
                repo = user.get_repo(repo_name)
                
                # Establecer topics
                repo.edit(topics=topics)
                
                topics_str = ", ".join(topics)
                print(f"✅ {repo_name:<40} [{len(topics)} topics]")
                print(f"   └─ {topics_str}")
                success_count += 1
                
            except GithubException as e:
                print(f"❌ {repo_name:<40} [Error]")
                print(f"   └─ {str(e)}")
                error_count += 1
                failed_repos.append((repo_name, str(e)))
            except Exception as e:
                print(f"❌ {repo_name:<40} [Error]")
                print(f"   └─ {str(e)}")
                error_count += 1
                failed_repos.append((repo_name, str(e)))
        
        # Resumen
        print("\n" + "="*60)
        print(f"✅ Éxito: {success_count} repositorios configurados")
        print(f"❌ Errores: {error_count} repositorios")
        print("="*60)
        
        if failed_repos:
            print("\n📋 Repositorios con error:")
            for repo_name, error in failed_repos:
                print(f"  - {repo_name}: {error}")
        
        if success_count == len(REPOSITORIES):
            print("\n🎉 ¡Todos los repositorios han sido configurados exitosamente!")
        
    except GithubException as e:
        print(f"❌ Error de autenticación SSH:")
        print(f"   {str(e)}\n")
        print("💡 Soluciones:")
        print("   1. Verifica que tengas una clave SSH configurada:")
        print("      ssh-keyscan github.com >> ~/.ssh/known_hosts")
        print("   2. Prueba la conexión SSH:")
        print("      ssh -T git@github.com")
        print("   3. Si no tienes SSH configurado, genera una clave:")
        print("      ssh-keygen -t ed25519 -C 'tu_email@example.com'")
        print("   4. Añade la clave pública a GitHub:")
        print("      https://github.com/settings/keys")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error inesperado: {str(e)}")
        sys.exit(1)

def main():
    """Función principal."""
    
    print("🔑 GitHub Topics Setter (SSH Mode)")
    print("="*60)
    print("Este script usa SSH para conectarse a GitHub.")
    print("Si no tienes SSH configurado, ejecuta primero:\n")
    print("  ssh -T git@github.com\n")
    print("="*60 + "\n")
    
    set_topics_with_ssh()

if __name__ == "__main__":
    main()
