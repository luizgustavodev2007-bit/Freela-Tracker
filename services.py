import json
import os

class ReportService:
    @staticmethod
    def export_to_json(data, filename="relatorio_projetos.json"):
        """Exporta uma lista de dicionários para um arquivo JSON."""
        try:
            filepath = os.path.join(os.getcwd(), filename)
            with open(filepath, 'w', encoding='utf-8') as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
            return filepath
        except Exception as e:
            raise IOError(f"Erro ao salvar o relatório: {str(e)}")