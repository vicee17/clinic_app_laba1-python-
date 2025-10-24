class ClinicException(Exception):
    pass

class PatientNotFoundException(ClinicException):
    pass

class DoctorNotFoundException(ClinicException):
    pass

class AppointmentNotFoundException(ClinicException):
    pass

class InvalidDateException(ClinicException):
    pass