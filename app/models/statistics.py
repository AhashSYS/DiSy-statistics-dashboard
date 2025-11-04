from sqlalchemy import Column, Integer, String, Boolean, TIMESTAMP, DECIMAL, Table
from sqlalchemy.inspection import inspect
from typing import Dict, Any, Optional
from datetime import datetime

from app.models.database import Base


class Statistics(Base):
    
    __tablename__ = "tblStatistics"
    __table__: Table

    statistics_id = Column(Integer, primary_key=True, autoincrement=True)
    aantalArtsenMetRecenteBehandeling = Column(Integer, nullable=True)
    Klant = Column(String(255), nullable=True)
    DatabaseVersie = Column(DECIMAL(5,2), nullable=True)
    FrontendVersie = Column(Integer, nullable=True)
    AccessVersion = Column(String(100), nullable=True)
    WindowsVersionDescription = Column(String(100), nullable=True)
    UserCount = Column(Integer, nullable=True)
    AgendaTonen = Column(Boolean, nullable=False, default=False)
    AgendaNieuweStijl = Column(Boolean, nullable=False, default=False)
    AgendaAfspraakstadiumTonen = Column(Boolean, nullable=False, default=False)
    AgendaMMKnopTonen = Column(Boolean, nullable=False, default=False)
    AgendaLocatieselectieTonen = Column(Boolean, nullable=False, default=False)
    AgendaWerktijden = Column(Boolean, nullable=False, default=False)
    MeerInfoTabTonen = Column(Boolean, nullable=False, default=False)
    DOTTabTonen = Column(Boolean, nullable=False, default=False)
    ReceptenTonen = Column(Boolean, nullable=False, default=False)
    TabNietVerzekerdeZorgTonen = Column(Boolean, nullable=False, default=False)
    TabHuidtherapieTonen = Column(Boolean, nullable=False, default=False)
    TabGGZTonen = Column(Boolean, nullable=False, default=False)
    TabFotoTonen = Column(Boolean, nullable=False, default=False)
    TabDureGeneesmiddelenTonen = Column(Boolean, nullable=False, default=False)
    TabMedicatieprofielTonen = Column(Boolean, nullable=False, default=False)
    ModuleVragenlijst = Column(Boolean, nullable=False, default=False)
    ModuleZIB = Column(Boolean, nullable=False, default=False)
    ModuleEDISend = Column(Boolean, nullable=False, default=False)
    ModuleEDIReceive = Column(Boolean, nullable=False, default=False)
    ModuleWebcam = Column(Boolean, nullable=False, default=False)
    ModuleOnlineAgenda = Column(Boolean, nullable=False, default=False)
    ModuleWijzigingsverzoek = Column(Boolean, nullable=False, default=False)
    ModuleNotify = Column(Boolean, nullable=False, default=False)
    PasfotoViaWebcam = Column(Boolean, nullable=False, default=False)
    MedicijnbundelTonen = Column(Boolean, nullable=False, default=False)
    PasfotoTonen = Column(Boolean, nullable=False, default=False)
    WIDSBVZControleViaWebService = Column(Boolean, nullable=False, default=False)
    ExportPatient = Column(Boolean, nullable=False, default=False)
    DocumentatietypeTonen = Column(Boolean, nullable=False, default=False)
    FacturenOpPapierInBatch = Column(Boolean, nullable=False, default=False)
    PopupTonen = Column(Boolean, nullable=False, default=False)
    StickersAfdrukken = Column(Boolean, nullable=False, default=False)
    VerslagRichText = Column(Boolean, nullable=False, default=False)
    IntegratieWebCount = Column(Integer, nullable=False, default=0)
    IntegratieNoWebCount = Column(Integer, nullable=False, default=0)
    MedewerkerArtsCount = Column(Integer, nullable=True)
    MedewerkerGeenArtsCount = Column(Integer, nullable=True)
    SpecialismeCount = Column(Integer, nullable=False, default=0)
    VerwijzingCount365 = Column(Integer, nullable=False, default=0)
    BackendType = Column(String(15), nullable=True)
    Statistics_datum_en_tijd = Column(TIMESTAMP, nullable=False, server_default='CURRENT_TIMESTAMP')
    IPAddress = Column(String(15), nullable=True)
    SQLServerVersion = Column(String(128), nullable=True)
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Convert model instance to dictionary
        
        Returns:
            Dictionary representation of the statistics record
        """
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}
    
    def __repr__(self) -> str:
        """String representation of the model"""
        return f"<Statistics(id={self.statistics_id}, client='{self.Klant}', db_version={self.DatabaseVersie})>"