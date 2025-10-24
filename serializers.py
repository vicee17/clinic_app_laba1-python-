from abc import ABC, abstractmethod
from typing import List, Dict, Any
import xml.etree.ElementTree as ET
from xml.dom import minidom
import json

from models import * 


class Serializer(ABC):
    @abstractmethod
    def to_file(self, data: List[Any], filename: str) -> None:
        pass

    @abstractmethod
    def from_file(self, filename: str) -> List[Dict[str, Any]]:
        pass


class JSONSerializer(Serializer):
    def to_file(self, data: List[Any], filename: str) -> None:
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump([obj.to_dict() for obj in data], f, indent=2, default=str)
            print(f"Data saved to {filename}")
        except IOError as e:
            print(f"Error saving to {filename}: {e}")
            raise Exception(f"Failed to save to {filename}: {str(e)}")

    def from_file(self, filename: str) -> List[Dict[str, Any]]:
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
            print(f"Data loaded from {filename}")
            return data
        except (IOError, json.JSONDecodeError) as e:
            print(f"Error loading from {filename}: {e}")
            raise Exception(f"Failed to load from {filename}: {str(e)}")


class XMLSerializer(Serializer):
    def to_file(self, data: List[Any], filename: str) -> None:
        try:
            root = ET.Element("data")
            for item in data:
                elem = ET.SubElement(root, "item")
                for key, value in item.to_dict().items():
                    child = ET.SubElement(elem, key)
                    child.text = str(value)
            xml_str = minidom.parseString(ET.tostring(root)).toprettyxml(indent="  ")
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(xml_str)
            print(f"Data saved to {filename}")
        except Exception as e:
            print(f"Error saving to {filename}: {e}")
            raise Exception(f"Failed to save to {filename}: {str(e)}")

    def from_file(self, filename: str) -> List[Dict[str, Any]]:
        try:
            tree = ET.parse(filename)
            root = tree.getroot()
            data = []
            for item in root.findall('item'):
                item_dict = {child.tag: child.text for child in item}
                data.append(item_dict)
            print(f"Data loaded from {filename}")
            return data
        except (IOError, ET.ParseError) as e:
            print(f"Error loading from {filename}: {e}")
            raise Exception(f"Failed to load from {filename}: {str(e)}")