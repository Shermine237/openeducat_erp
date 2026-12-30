###############################################################################
#
#    OpenEduCat Inc
#    Copyright (C) 2009-TODAY OpenEduCat Inc(<https://www.openeducat.org>).
#
#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU Lesser General Public License as
#    published by the Free Software Foundation, either version 3 of the
#    License, or (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU Lesser General Public License for more details.
#
#    You should have received a copy of the GNU Lesser General Public License
#    along with this program.  If not, see <http://www.gnu.org/licenses/>.
#
###############################################################################

import time
from datetime import timedelta
from logging import info

from odoo import fields

from .test_attendance_common import TestAttendanceCommon


class TestAttendanceRegister(TestAttendanceCommon):

    def setUp(self):
        super(TestAttendanceRegister, self).setUp()

    def test_case_attendance_register(self):
        register = self.op_attendance_register.search([])
        for record in register:
            pass
            # info('      Attendance Register : %s' % record.name)
            # info('      Course : %s' % record.course_id.name)
            # info('      Code : %s' % record.code)


class TestAttendanceSheet(TestAttendanceCommon):

    def setUp(self):
        super(TestAttendanceSheet, self).setUp()

    def test_case_attendance_sheet(self):
        register = self.env.ref(
            'openeducat_attendance.op_attendance_register_1',
            raise_if_not_found=False,
        )
        if not register:
            course = self.env['op.course'].search([], limit=1)
            if not course:
                course = self.env['op.course'].create({
                    'name': 'Attendance Course',
                    'code': 'ATT-C1',
                })
            batch = self.env['op.batch'].search(
                [('course_id', '=', course.id)], limit=1)
            if not batch:
                batch = self.env['op.batch'].create({
                    'name': 'Attendance Batch',
                    'code': 'ATT-B1',
                    'course_id': course.id,
                    'start_date': time.strftime('%Y-01-01'),
                    'end_date': time.strftime('%Y-12-31'),
                })
            register = self.env['op.attendance.register'].create({
                'name': 'AS Register',
                'code': 'AS-REG-1',
                'course_id': course.id,
                'batch_id': batch.id,
            })
        # Demo sheets already cover today-31 through today for this
        # register. A sheet with no session shares that slot, so pick
        # a free date instead of the first of the month.
        attendance_date = fields.Date.today() + timedelta(days=40)
        while self.env['op.attendance.sheet'].search_count([
            ('register_id', '=', register.id),
            ('attendance_date', '=', attendance_date),
            ('session_id', '=', False),
        ]):
            attendance_date += timedelta(days=1)
        sheet = self.op_attendance_sheet.create({
            'name': 'AS',
            'attendance_date': attendance_date,
            'register_id': register.id,
        })
        # info('  Details Of Attendance Sheet:.....')
        for record in sheet:
            record.attendance_draft()
            record.attendance_start()
            record.attendance_done()
            record.attendance_cancel()


class TestAttendanceLine(TestAttendanceCommon):

    def setUp(self):
        super(TestAttendanceLine, self).setUp()

    def test_case_attendance_line(self):
        line = self.op_attendance_line.search([])
        # info('  Details Of Attendance Lines:.....')
        for record in line:
            pass
            # info('      Attendance Sheet : %s' % record.attendance_id.name)
            # info('      Student : %s' % record.student_id.name)
            # info('      Register : %s' % record.register_id.name)
            # info('      Present : %s' % record.present)


class TestAttendanceWizard(TestAttendanceCommon):

    def setUp(self):
        super(TestAttendanceWizard, self).setUp()

    def test_case_attendance_wizard(self):
        student = self.op_attendance_wizard.create({
            'from_date': time.strftime('%Y-%m-01'),
            'to_date': time.strftime('%Y-%m-01')
        })
        student.print_report()
